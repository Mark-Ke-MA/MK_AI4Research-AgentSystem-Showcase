# Running Synthetic Tests

[中文](../docs/VERIFICATION.md) | English

This repository includes the pure Cleanup planning model and read-only Observer protocol tests. Use Python 3.10+ and a POSIX-compatible environment. Tests create their own temporary materials and do not connect to real sessions, SSH, or model services.

## Cleanup

Run from the repository root:

```sh
(cd facilities/cleanup && python3 -B -m unittest discover -s tests -v)
```

Tests check the grace period, reference relationships, activity, deletion order, and failure propagation. The 14 selected tests passed on macOS with Python 3.14. The real session-deletion client is not included.

## Observer

Run from the repository root:

```sh
(cd facilities/observer && python3 -B -m unittest discover -s tests -v)
```

Tests check path restrictions, read-only operations, and input boundaries. Observer opens ancestor directories one level at a time using directory descriptors; a restricted sandbox may return `Operation not permitted` at this step.

In the existing restricted environment, 7 of the 14 tests errored because of this limitation. The remaining passing results are also insufficient on their own to establish complete path safety. Full verification requires an isolated environment that permits the relevant directory traversal. The program retains its original no-follow checks.

The persona-instruction renderer illustrates another facility; its deployment functionality is outside the test scope above. See [persona sources](../facilities_en/persona-source/README.md) to understand how it works.
