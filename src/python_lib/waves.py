"""Conflict-aware parallel wave planner for multi-agent task dispatch."""

from __future__ import annotations

from collections.abc import Mapping, Sequence


def _normalize_path(raw: object) -> str:
    if not isinstance(raw, str):
        raise ValueError(f"Task file entry must be a string, got {type(raw).__name__}.")
    text = raw.strip().replace("\\", "/")
    while text.startswith("./"):
        text = text[2:]
    if not text:
        raise ValueError("Task file entry must be a non-empty path string.")
    return text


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
    if not isinstance(tasks, Mapping):
        raise ValueError("tasks must be a mapping of task ids to file path sequences.")

    normalized: list[tuple[str, set[str]]] = []
    for raw_id, raw_paths in tasks.items():
        if not isinstance(raw_id, str) or not raw_id.strip():
            raise ValueError("Task id must be a non-empty string.")
        task_id = raw_id.strip()
        if isinstance(raw_paths, (str, bytes)) or not isinstance(raw_paths, Sequence):
            raise ValueError(f"Task '{task_id}' files must be a non-empty sequence of paths.")
        if not raw_paths:
            raise ValueError(f"Task '{task_id}' must declare at least one file path.")
        normalized.append((task_id, {_normalize_path(entry) for entry in raw_paths}))

    normalized.sort(key=lambda item: item[0])
    waves: list[list[str]] = []
    wave_files: list[set[str]] = []
    for task_id, files in normalized:
        for index, taken in enumerate(wave_files):
            if taken.isdisjoint(files):
                waves[index].append(task_id)
                taken.update(files)
                break
        else:
            waves.append([task_id])
            wave_files.append(set(files))
    return waves
