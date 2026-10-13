# Restricted SSH observation entry point

English | [简体中文](../../facilities/observer/README.md)

The reference implementation uses a dedicated restricted OpenSSH key under the owner's OS account with a forced command, preserving the owner's existing full-access SSH entry point. The fixed program offers only data operations such as roots, list, read, and status. It parses quoted tokens without executing shell text.

The excerpt reloads policy on each request, traverses each path component using directory descriptors and no-follow semantics, rejects traversal through symlinks and reads of multiply hard-linked text files, and bounds suffixes, chunk sizes, and directory scans. Exclusions apply across root aliases; pagination is not a consistent filesystem snapshot.

The public [`observer.py`](../../facilities/observer/observer.py) only replaces the original private home/policy paths with a local synthetic fixture and an empty example policy. Empty roots expose no files; tests create their own temporary roots. The original [`fixture-root/`](../../facilities/observer/fixture-root/) is a synthetic status target. No SSH configuration, keys, or installation scripts are included.

```sh
# Run from the repository root; does not connect to SSH or the network.
(cd facilities/observer && python3 -B -m unittest discover -s tests -v)
```

A restrictive sandbox may block opening parent directories component by component. See [verification notes](../../docs_en/VERIFICATION.md) for test-environment requirements and known limitations.

This design restricts the protocol available to one key, not the capabilities of every process under the same OS login. An independent agent sandbox must also isolate the owner's full-access credentials and connection reuse. Program tests do not constitute security acceptance of the entire SSH host.
