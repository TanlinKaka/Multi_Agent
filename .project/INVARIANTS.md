# Invariants

One line per portable invariant from `.riglock/invariants/*.json`.

- `no-bare-except`: Library code must catch specific exception types instead of swallowing everything. — rule `forbidden_regex` pattern `^\s*except\s*:` on `src/**/*.py`
- `no-eval`: Never call eval() inside library code. — rule `forbidden_call` pattern `eval` on `src/**/*.py`
- `no-print-in-lib`: Libraries return values instead of printing to stdout. — rule `forbidden_call` pattern `print` on `src/**/*.py`
