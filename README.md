# python-lib skeleton

Standard-library-only Python library layout created by `riglock skeleton init`.

- `src/python_lib/` — library package (feature modules live here).
- `tests/` — acceptance tests (`test_<name>_happy`, `test_<name>_edge`, `test_<name>_error`).
- `pyproject.toml` — strict `ruff` + `mypy` configuration (dogfooded by `mypy`/`ruff` when installed).
- `.project/FEATURE_MAP.json` — closed-loop contract template (fill the 4 root fields and `features`).
- `.project/RISK_POLICY.json` — gate policy (scope limits + toolchain opt-in).
- `.riglock/invariants/` — self-verifying invariants (red/green examples checked before acceptance).
- `.riglock/architecture_boundaries.json` — layer boundary rules enforced by `git_gate` and `ci-verify`.
- `.riglock/baseline.json` — import/API/cyclomatic ratchet baseline (`riglock ratchet check`).

## Quick start

`python_lib` is stdlib-only and importable straight from `src/` with no installation step.
The package root intentionally exports no callables (`__all__` stays empty); public interfaces
are locked per feature in `.project/FEATURE_MAP.json` (currently
`python_lib.waves.plan_parallel_waves`).

Run the package smoke test — the locked acceptance command for the `python-lib-core` feature:

```sh
python tests/test_smoke.py
```

## Merge gates

`main` requires both jobs from `.github/workflows/riglock.yml` to pass on pull requests:

- `riglock zero-token guardrails` — runs `riglock check` (alias `riglock pre-commit`) on the diff.
- `riglock ci-verify (proof envelope)` — runs `riglock ci-verify` on the PR base/head and enforces
  a `riglock-proof-v1` envelope for standard/high-risk diffs.

Fast-path PRs (at most 5 changed files, at most 150 changed lines, no edits to existing tests,
no protected path touched) pass without a proof envelope. Larger diffs, test edits, or protected
path edits require a proof envelope whose `base_sha`/`head_sha` match the PR exactly. Cleared
proofs are archived under `.riglock/proofs/`.

Next steps:

```sh
riglock invariant verify --all --repo .
riglock ratchet check --repo .
riglock render --repo .
riglock confirm --repo .
```
