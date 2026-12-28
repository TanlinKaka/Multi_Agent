# Acceptance Commands

Expected: every locked command runs RED against the locked skeleton stubs before implementation and GREEN (exit 0) after implementation.

## Locked Commands

| Feature | Locked command | Expected | Status | Acceptance test hashes |
| --- | --- | --- | --- | --- |
| `context-governance` | `(unlocked)` | exit 0 (green) | red (stub baseline) | (none) |
| `guardrail-ci` | `(unlocked)` | exit 0 (green) | red (stub baseline) | (none) |
| `orca-host-contract` | `(unlocked)` | exit 0 (green) | red (stub baseline) | (none) |
| `parallel-waves` | `{PYTHON} tests/test_waves.py` | exit 0 (green) | red (stub baseline) | `tests/test_waves.py`: `a93fa228a7da80aaeac7950ee459e98bc4400a7d3b619ab15c4a59854cefd462` |
| `python-lib-core` | `{PYTHON} tests/test_smoke.py` | exit 0 (green) | red (stub baseline) | `tests/test_smoke.py`: `7d9d930aa000729993f5c27d58ce1535b1a84b92b09a85779edec0f355d14505` |
| `skills-library` | `(unlocked)` | exit 0 (green) | red (stub baseline) | (none) |

## Acceptance Test File Hashes

- `tests/test_smoke.py`: `7d9d930aa000729993f5c27d58ce1535b1a84b92b09a85779edec0f355d14505`
- `tests/test_waves.py`: `a93fa228a7da80aaeac7950ee459e98bc4400a7d3b619ab15c4a59854cefd462`
