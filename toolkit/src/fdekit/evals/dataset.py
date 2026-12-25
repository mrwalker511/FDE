"""JSONL datasets of eval cases.

One case per line:

    {"id": "d-001", "input": "...", "expected": "wrong_code", "tags": ["cardiology"]}

`input` and `expected` can be any JSON value. `tags` drive the per-slice table in the
report. Use `split` ("dev" or "test") to keep a held-out set you never tune against.
"""

from __future__ import annotations

import json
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
    """Load cases from a JSONL file, optionally keeping only one split."""
    cases: list[Case] = []
    seen: set[str] = set()
    for lineno, raw in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise DatasetError(f"{path}:{lineno}: invalid JSON ({exc.msg})") from exc
        if not isinstance(row, dict) or "id" not in row or "input" not in row:
            raise DatasetError(f"{path}:{lineno}: each case needs an 'id' and an 'input'")
        case_id = str(row["id"])
        if case_id in seen:
            raise DatasetError(f"{path}:{lineno}: duplicate case id {case_id!r}")
        seen.add(case_id)
        cases.append(
            Case(
                id=case_id,
                input=row["input"],
                expected=row.get("expected"),
                tags=tuple(str(t) for t in row.get("tags", [])),
                split=str(row.get("split", "dev")),
                metadata=dict(row.get("metadata", {})),
            )
        )
    if split is not None:
        cases = [c for c in cases if c.split == split]
    return cases
