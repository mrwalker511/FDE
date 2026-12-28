"""Week 3 exercise: load eval cases from a JSONL file.

Write `load_cases(path, split=None)`. The file has one JSON object per line:

    {"id": "d-001", "input": "<letter>", "expected": "out_of_network",
     "tags": ["cardiology"], "split": "dev"}

Rules:

- Skip blank lines and lines that start with `//` (comments).
- Each row must be an object with an `id` and an `input`; otherwise raise DatasetError.
- Invalid JSON raises DatasetError. Every DatasetError message starts with `path:lineno:`,
  so a teammate can open the bad line, and says what's wrong ("invalid JSON", "each case
  needs an 'id' and an 'input'", "duplicate case id").
- `id` becomes a string; two rows with the same id raise DatasetError.
- `expected` defaults to None, `tags` to (), `split` to "dev", `metadata` to {}.
- With `split` set, return only the cases in that split, in file order.

Run the tests from toolkit/:  uv run pytest exercises/load_cases
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


class DatasetError(ValueError):
    """Raised when a dataset file is malformed."""


@dataclass(frozen=True)
class Case:
    id: str
    input: Any
    expected: Any = None
    tags: tuple[str, ...] = ()
    split: str = "dev"
    metadata: dict[str, Any] = field(default_factory=dict)


def load_cases(path: str | Path, *, split: str | None = None) -> list[Case]:
    raise NotImplementedError("write load_cases")
