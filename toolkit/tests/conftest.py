from __future__ import annotations

from pathlib import Path

import pytest

TOOLKIT = Path(__file__).resolve().parents[1]


@pytest.fixture
def toolkit_dir() -> Path:
    return TOOLKIT


@pytest.fixture
def denials_dataset(toolkit_dir: Path) -> Path:
    return toolkit_dir / "examples" / "denials" / "cases.jsonl"
