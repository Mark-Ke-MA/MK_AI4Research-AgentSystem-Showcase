"""Synthetic boundary tests; no SSH, live state or private files are accessed."""

import os
import sys
from pathlib import Path
import tempfile
import unittest

import json
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from observer import Denied, MAX_READ, dispatch, load_policy


class Boundaries(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='ssh-observer-', dir=str(Path(tempfile.gettempdir()).resolve()))
        self.root = Path(self.tmp.name)
        self.docs = self.root / 'docs'
        self.docs.mkdir()
        self.file = self.docs / 'README.md'
        self.file.write_text('synthetic contents\n')
        self.roots = {'docs': str(self.docs)}

    def tearDown(self):
        self.tmp.cleanup()

    def denied(self, request):
        with self.assertRaises((Denied, OSError, UnicodeError, ValueError)):
            dispatch(request, self.roots)

    def test_regular_read_and_list(self):
        self.assertEqual(dispatch('read docs README.md', self.roots)['content'], 'synthetic contents\n')
        entries = dispatch('list docs .', self.roots)['entries']
        self.assertEqual([(e['name'], e['type'], e['access']) for e in entries],
                         [('README.md', 'file', 'text')])

    def test_no_shell_or_write_operations(self):
        for cmd in ['sh', 'rm docs README.md', 'read docs README.md > deleted',
                    'read docs README.md; touch sentinel', 'list docs . && id',
                    'sftp', 'scp -t .', 'read docs $(id)', 'read docs `id`']:
            with self.subTest(cmd=cmd):
                self.denied(cmd)
        self.assertEqual(self.file.read_text(), 'synthetic contents\n')
        self.assertEqual(sorted(p.name for p in self.docs.iterdir()), ['README.md'])

    def test_no_path_escape_or_hidden_content(self):
        for path in ['../outside.md', '/etc/passwd', '.git/config', 'a/../../outside.md',
                     'a//README.md', 'secrets/key.md', 'auth.json', '.env.local']:
            with self.subTest(path=path):
                self.denied('read docs ' + path)

    def test_symlink_files_and_directories(self):
        outside = self.root / 'outside.md'
        outside.write_text('not shared')
        (self.docs / 'linked.md').symlink_to(outside)
        (self.docs / 'linked-dir').symlink_to(self.root, target_is_directory=True)
        self.denied('read docs linked.md')
        self.denied('read docs linked-dir/outside.md')
        names = [e['name'] for e in dispatch('list docs .', self.roots)['entries']]
        self.assertIn('linked.md', names)
        self.assertIn('linked-dir', names)
        self.assertTrue(all(e['access'] == 'metadata_only' for e in
            dispatch('list docs .', self.roots)['entries'] if e['type'] == 'symlink'))

    def test_special_file_cannot_block_reader(self):
        os.mkfifo(self.docs / 'pipe.md')
        self.denied('read docs pipe.md')

    def test_utf8_chunk_boundary(self):
        body = 'a' * (MAX_READ - 1) + '博士\n'
        self.file.write_text(body)
        first = dispatch('read docs README.md', self.roots)
        second = dispatch('read docs README.md ' + str(first['next_offset']), self.roots)
        self.assertEqual(first['content'] + second['content'], body)
        self.assertIsNone(second['next_offset'])

    def test_policy_edit_applies_without_code_change(self):
        policy_path = self.root / 'allowlist.json'
        policy = {'roots': self.roots, 'text_suffixes': ['.md'], 'exclude_components': []}
        policy_path.write_text(json.dumps(policy))
        first = load_policy(policy_path)
        self.assertIn('docs', dispatch('roots', first['roots'])['roots'])
        policy['roots'] = {}
        policy_path.write_text(json.dumps(policy))
        second = load_policy(policy_path)
        with self.assertRaises(Denied):
            dispatch('read docs README.md', second['roots'])

    def test_bad_policy_is_not_defaulted(self):
        policy_path = self.root / 'allowlist.json'
        for body in ['{', '{}', '{"roots": {}, "roots": {}}',
                     '{"roots": {"x": "../escape"}, "text_suffixes": [], "exclude_components": []}']:
            policy_path.write_text(body)
            with self.assertRaises(Denied):
                load_policy(policy_path)

    def test_policy_changes_visibility_not_operations(self):
        (self.docs / 'config.json').write_text('{}')
        (self.docs / 'private').mkdir()
        (self.docs / 'private' / 'note.md').write_text('synthetic')
        with self.assertRaises(Denied):
            dispatch('read docs private/note.md', self.roots, {'.md'}, {'private'})
        self.assertEqual(dispatch('read docs config.json', self.roots, {'.json'}, set())['content'], '{}')
        with self.assertRaises(Denied):
            dispatch('write docs config.json', self.roots, {'.json'}, set())

    def test_offsets_and_unknown_roots(self):
        for request in ['read docs README.md -1', 'read docs README.md 99999999999999999999',
                        'read docs README.md 999', 'read other README.md',
                        'list docs . extra']:
            self.denied(request)

    def test_hidden_and_legacy_are_readable(self):
        for directory in ('.vscode', 'Legacy'):
            (self.docs / directory).mkdir()
            (self.docs / directory / 'note.md').write_text('ordinary')
            self.assertEqual(dispatch('read docs ' + directory + '/note.md', self.roots)['content'], 'ordinary')

    def test_exclusions_apply_across_root_aliases(self):
        secret = self.docs / 'secrets'
        secret.mkdir()
        (secret / 'note.md').write_text('synthetic secret')
        for roots, request in (({'all': str(self.docs)}, 'read all secrets/note.md'),
                               ({'nested': str(secret)}, 'read nested note.md')):
            with self.assertRaises(Denied):
                dispatch(request, roots)
        (self.docs / 'auth.json.bak').write_text('{}')
        with self.assertRaises(Denied):
            dispatch('read docs auth.json.bak', self.roots, {'.bak'})

    def test_hardlinks_and_binary_are_metadata_only(self):
        os.link(self.file, self.docs / 'linked.md')
        (self.docs / 'current.tar.gz').write_bytes(b'\x00\xff')
        with self.assertRaises(Denied):
            dispatch('read docs linked.md', self.roots)
        with self.assertRaises(Denied):
            dispatch('read docs current.tar.gz', self.roots)
        entries = dispatch('list docs .', self.roots)['entries']
        self.assertTrue(all(e['access'] == 'metadata_only' for e in entries))

    def test_directory_pagination(self):
        for i in range(205):
            (self.docs / ('file-%03d.md' % i)).touch()
        first = dispatch('list docs .', self.roots)
        second = dispatch('list docs . ' + str(first['next_offset']), self.roots)
        self.assertEqual(len(first['entries']), 200)
        self.assertEqual(len(second['entries']), 6)
        self.assertIsNone(second['next_offset'])
        self.assertEqual(len({e['name'] for e in first['entries'] + second['entries']}), 206)


if __name__ == '__main__':
    unittest.main()
