"""Acceptance tests for python_lib.waves.plan_parallel_waves (happy / edge / error)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.python_lib.waves import plan_parallel_waves  # noqa: E402


class TestPlanParallelWaves(unittest.TestCase):
    def test_plan_parallel_waves_happy(self) -> None:
        tasks = {
            "task-a": ["src/a.py"],
            "task-b": ["src/b.py"],
            "task-c": ["src/a.py", "src/c.py"],
        }
        waves = plan_parallel_waves(tasks)
        self.assertEqual(waves, [["task-a", "task-b"], ["task-c"]])

    def test_plan_parallel_waves_edge(self) -> None:
        tasks = {
            "t2": ["src\\mod.py"],
            "t1": ["./src/mod.py"],
        }
        waves = plan_parallel_waves(tasks)
        self.assertEqual(waves, [["t1"], ["t2"]])
        empty = plan_parallel_waves({})
        self.assertEqual(empty, [])

    def test_plan_parallel_waves_error(self) -> None:
        with self.assertRaises(ValueError):
            plan_parallel_waves({"": ["src/a.py"]})
        with self.assertRaises(ValueError):
            plan_parallel_waves({"t1": []})
        with self.assertRaises(ValueError):
            plan_parallel_waves({"t1": "src/a.py"})
        with self.assertRaises(ValueError):
            plan_parallel_waves({"t1": 123})
        with self.assertRaises(ValueError):
            plan_parallel_waves({"t1": [123]})


if __name__ == "__main__":
    unittest.main()
