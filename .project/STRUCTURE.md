# Skeleton Structure

Locked skeleton source text (任务期间不可改 / must not be modified during the task).

Skeleton defaults hash: `09eb6ab780904567234d09b90636f6bbfe44da39a57652dc477573fc8cf9b070`

## `src/python_lib/__init__.py`

```python
"""python-lib skeleton package: add feature modules under this package."""

__all__: list[str] = []
```

## `src/python_lib/waves.py`

```python
"""Conflict-aware parallel wave planner for multi-agent task dispatch."""

from __future__ import annotations

from collections.abc import Mapping, Sequence


def plan_parallel_waves(tasks: Mapping[str, Sequence[str]]) -> list[list[str]]:
    """Group tasks into conflict-free parallel waves.

    Two tasks conflict when their normalized file paths intersect. Tasks are
    placed in ascending task-id order into the first wave without conflicts,
    otherwise a new wave is appended. Paths are normalized by replacing
    backslashes with slashes and stripping surrounding whitespace plus any
    leading "./". Returns a list of waves, each listing task ids in ascending
    order. Raises ValueError for empty task ids, empty file lists, or
    empty/non-string file entries.
    """
    raise NotImplementedError("plan_parallel_waves")
```

