# Project Contract

## 目标

Minimal python-lib skeleton for the Multi_Agent workspace plus its Orca host contract, RigLock skills, guardrail CI and context governance.

## 不做的事

- Full 8-tier model routing
- Automatic merge
- Container sandboxing

## 输入输出

python_lib is an importable, stdlib-only package; public callables are locked per feature via public_interfaces (plan_parallel_waves in python_lib.waves) and __all__ stays empty at the package root.

## 验收跑法

- `context-governance`: `(未声明 fast_test_cmd)` — Feature map and context-size baseline that bound prompt growth for future worker tasks.
- `guardrail-ci`: `(未声明 fast_test_cmd)` — Zero-token guardrail workflow, risk policy, verification commands, gitignore hygiene, architecture boundaries, ratchet baseline and invariants.
- `orca-host-contract`: `(未声明 fast_test_cmd)` — Orca host entry contract: SOUL.md plus charter, manifest and install-state rendered by riglock init.
- `parallel-waves`: `{PYTHON} tests/test_waves.py` — Conflict-aware parallel wave planner: groups tasks into sequential waves so no wave shares a file path.
- `python-lib-core`: `{PYTHON} tests/test_smoke.py` — Imports-only python-lib package skeleton with its smoke test, pyproject config and README.
- `skills-library`: `(未声明 fast_test_cmd)` — On-demand RigLock skill definitions mounted under dept/skills (zero resident tokens).
