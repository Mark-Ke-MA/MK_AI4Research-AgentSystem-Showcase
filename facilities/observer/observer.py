#!/usr/bin/env python3
"""SSH forced-command observer; mutable policy, fixed read-only operations.

Protocol: help | roots | list ROOT PATH | read ROOT PATH [OFFSET] | status
Arguments are shell-quoted tokens, parsed as data and never executed as shell.
Read operations walk directory descriptors with O_NOFOLLOW, including parents.
"""

from fnmatch import fnmatchcase
import json
import os
from pathlib import Path
import shlex
import stat
import sys


OWNER_HOME = str(Path(__file__).resolve().parent / 'fixture-root')
POLICY_PATH = str(Path(__file__).resolve().parent / 'allowlist.example.json')
DEFAULT_SUFFIXES = {'.md', '.txt', '.py', '.go', '.sh', '.toml', '.yaml', '.yml'}
DEFAULT_EXCLUDED = {'secrets', 'credentials', '.credentials', 'auth.json*', '.env', '.env.*', '.git'}
MAX_READ = 65536
MAX_LIST = 200
MAX_SCAN = 20000


class Denied(Exception):
    pass



def load_policy(path=POLICY_PATH):
    """JSON is data only. Invalid edits stop requests with an actionable error."""
    try:
        with open(path, encoding='utf-8') as stream:
            policy = json.load(stream, object_pairs_hook=unique_keys)
    except (OSError, ValueError) as exc:
        raise Denied('policy_load_failed: ' + type(exc).__name__)
    if not isinstance(policy, dict) or set(policy) != {
        'roots', 'text_suffixes', 'exclude_components'
    }:
        raise Denied('policy_fields: roots, text_suffixes, exclude_components')
    roots = policy['roots']
    if not isinstance(roots, dict):
        raise Denied('policy_roots_must_be_object')
    for alias, root in roots.items():
        if (not alias or not alias.isascii()
                or any(c not in 'abcdefghijklmnopqrstuvwxyz0123456789-_' for c in alias)):
            raise Denied('policy_invalid_alias')
        if (not isinstance(root, str) or not root.startswith('/')
                or '\x00' in root or '..' in root.split('/')):
            raise Denied('policy_root_must_be_absolute_directory')
    for field in ('text_suffixes', 'exclude_components'):
        values = policy[field]
        if not isinstance(values, list) or any(not isinstance(v, str) or (not v and field != 'text_suffixes') for v in values):
            raise Denied('policy_invalid_' + field)
    if any((s and not s.startswith('.')) or '/' in s or s != s.lower()
           for s in policy['text_suffixes']):
        raise Denied('policy_invalid_text_suffixes')
    if any('/' in s or '\x00' in s for s in policy['exclude_components']):
        raise Denied('policy_invalid_exclude_components')
    return policy


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key')
        result[key] = value
    return result


def relative_parts(value, excluded):
    if value == '.':
        return []
    parts = value.split('/')
    if any(not p or p in ('.', '..') or '\x00' in p for p in parts):
        raise Denied('path_not_allowed')
    return parts


def excluded_path(path, patterns):
    return any(fnmatchcase(component.lower(), pattern.lower())
               for component in Path(path).parts for pattern in patterns)


def open_target(base, parts, directory=False):
    """Open without following a symlink in any configured or supplied component."""
    base_path = Path(base)
    if not base_path.is_absolute() or '..' in base_path.parts:
        raise Denied('invalid_root')
    combined = list(base_path.parts[1:]) + parts
    fd = os.open('/', os.O_RDONLY | os.O_DIRECTORY)
    try:
        for i, part in enumerate(combined):
            flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
            if i < len(combined) - 1 or directory:
                flags |= os.O_DIRECTORY
            child = os.open(part, flags, dir_fd=fd)
            os.close(fd)
            fd = child
        wanted = stat.S_ISDIR if directory else stat.S_ISREG
        if not wanted(os.fstat(fd).st_mode):
            raise Denied('unsupported_file_type')
        result, fd = fd, None
        return result
    finally:
        if fd is not None:
            os.close(fd)


def dispatch(command, roots, suffixes=DEFAULT_SUFFIXES, excluded=DEFAULT_EXCLUDED):
    if len(command) > 4096:
        raise Denied('request_too_long')
    try:
        args = shlex.split(command)
    except ValueError:
        raise Denied('invalid_request')
    if args == ['help']:
        return {'operations': ['roots', 'list ROOT PATH [OFFSET]', 'read ROOT PATH [OFFSET]', 'status']}
    if args == ['roots']:
        return {'roots': sorted(roots)}
    if args == ['status']:
        storage = os.statvfs(OWNER_HOME)
        return {'load_average': list(os.getloadavg()),
                'disk_available_bytes': storage.f_bavail * storage.f_frsize,
                'disk_total_bytes': storage.f_blocks * storage.f_frsize}
    if len(args) not in (3, 4) or args[0] not in ('read', 'list'):
        raise Denied('unknown_operation')
    operation, alias, relative = args[:3]
    if alias not in roots:
        raise Denied('invalid_request')
    parts = relative_parts(relative, excluded)
    target = Path(roots[alias]).joinpath(*parts)
    if excluded_path(target, excluded):
        raise Denied('content_excluded')
    offset_text = args[3] if len(args) == 4 else '0'
    if not offset_text.isascii() or not offset_text.isdecimal() or len(offset_text) > 19:
        raise Denied('invalid_offset')
    offset = int(offset_text)
    if offset > 2**63 - 1:
        raise Denied('invalid_offset')
    if operation == 'read':
        if not parts or Path(parts[-1]).suffix.lower() not in suffixes:
            raise Denied('file_type_not_allowed')
        fd = open_target(roots[alias], parts)
        try:
            info = os.fstat(fd)
            if info.st_nlink != 1:
                raise Denied('hardlinked_file_metadata_only')
            size = info.st_size
            if offset > size:
                raise Denied('offset_past_end')
            os.lseek(fd, offset, os.SEEK_SET)
            data = os.read(fd, MAX_READ)
            # A chunk may end mid-character. Preserve it for the next request.
            import codecs
            decoder = codecs.getincrementaldecoder('utf-8')('strict')
            content = decoder.decode(data, final=offset + len(data) >= size)
            consumed = len(data) - len(decoder.getstate()[0])
            position = offset + consumed
            return {'content': content, 'next_offset': position if position < size else None}
        finally:
            os.close(fd)
    fd = open_target(roots[alias], parts, directory=True)
    try:
        names = []
        with os.scandir(fd) as children:
            for child in children:
                if len(names) >= MAX_SCAN:
                    raise Denied('directory_scan_limit')
                names.append(child.name)
        names.sort()
        if offset > len(names):
            raise Denied('offset_past_end')
        entries = []
        for name in names[offset:offset + MAX_LIST]:
            try:
                info = os.stat(name, dir_fd=fd, follow_symlinks=False)
            except FileNotFoundError:
                continue
            kind = ('directory' if stat.S_ISDIR(info.st_mode) else
                    'file' if stat.S_ISREG(info.st_mode) else
                    'symlink' if stat.S_ISLNK(info.st_mode) else 'special')
            blocked = excluded_path(target / name, excluded)
            access = ('excluded' if blocked else 'list' if kind == 'directory' else
                      'text' if kind == 'file' and info.st_nlink == 1
                      and Path(name).suffix.lower() in suffixes else 'metadata_only')
            entries.append({'name': name, 'type': kind, 'bytes': info.st_size,
                            'mtime_unix': int(info.st_mtime), 'access': access})
        position = min(offset + MAX_LIST, len(names))
        return {'entries': entries, 'truncated': position < len(names),
                'next_offset': position if position < len(names) else None}
    finally:
        os.close(fd)


def main():
    try:
        policy = load_policy()
        if sys.argv[1:] == ['--check-policy']:
            for root in policy['roots'].values():
                fd = open_target(root, [], directory=True)
                os.close(fd)
            data = {'policy_valid': True, 'roots': sorted(policy['roots'])}
        elif sys.argv[1:]:
            raise Denied('invalid_arguments')
        else:
            data = dispatch(os.environ.get('SSH_ORIGINAL_COMMAND', ''),
                            policy['roots'], set(policy['text_suffixes']),
                            set(policy['exclude_components']))
        print(json.dumps({'ok': True, 'result': data}, ensure_ascii=True))
        return 0
    except (Denied, OSError, UnicodeError, ValueError) as exc:
        issue = str(exc) if isinstance(exc, Denied) else type(exc).__name__
        print(json.dumps({'ok': False, 'issue': issue}))
        return 1


if __name__ == '__main__':
    sys.exit(main())
