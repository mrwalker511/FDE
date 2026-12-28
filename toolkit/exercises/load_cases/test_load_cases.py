from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from types import ModuleType

import pytest

EXAMPLE = Path(__file__).resolve().parents[2] / "examples" / "denials" / "cases.jsonl"


@pytest.fixture
def mod(load: Callable[[str, str], ModuleType]) -> ModuleType:
    return load(__file__, "load_cases")


def write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "cases.jsonl"
    path.write_text(text, encoding="utf-8")
    return path


def test_loads_fields_and_defaults(mod: ModuleType, tmp_path: Path) -> None:
    path = write(
        tmp_path,
        '{"id": 1, "input": "a", "expected": "x", "tags": ["t"]}\n'
        '{"id": "2", "input": {"q": 1}, "split": "test", "metadata": {"src": "s"}}\n',
    )
    first, second = mod.load_cases(path)
    assert first.id == "1" and first.expected == "x" and first.tags == ("t",)
    assert first.split == "dev" and first.metadata == {}
    assert second.input == {"q": 1} and second.expected is None and second.tags == ()
    assert second.split == "test" and second.metadata == {"src": "s"}


def test_skips_blanks_and_comments(mod: ModuleType, tmp_path: Path) -> None:
    path = write(tmp_path, '// header\n\n   \n{"id": "a", "input": 1}\n')
    assert [c.id for c in mod.load_cases(path)] == ["a"]


def test_filters_by_split_in_file_order(mod: ModuleType, tmp_path: Path) -> None:
    path = write(
        tmp_path,
        '{"id": "a", "input": 1, "split": "test"}\n{"id": "b", "input": 2}\n'
        '{"id": "c", "input": 3, "split": "test"}\n',
    )
    assert [c.id for c in mod.load_cases(path, split="test")] == ["a", "c"]
    assert [c.id for c in mod.load_cases(path, split="dev")] == ["b"]


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("{not json}\n", "invalid JSON"),
        ('{"input": 1}\n', "needs an 'id'"),
        ('{"id": "a"}\n', "needs an 'id'"),
        ("[1, 2]\n", "needs an 'id'"),
        ('{"id": "a", "input": 1}\n{"id": "a", "input": 2}\n', "duplicate"),
    ],
)
def test_rejects_bad_rows(mod: ModuleType, tmp_path: Path, text: str, message: str) -> None:
    with pytest.raises(mod.DatasetError, match=message):
        mod.load_cases(write(tmp_path, text))


def test_error_names_the_line(mod: ModuleType, tmp_path: Path) -> None:
    path = write(tmp_path, '{"id": "a", "input": 1}\n\n{oops}\n')
    with pytest.raises(mod.DatasetError, match=r"cases\.jsonl:3:"):
        mod.load_cases(path)


def test_the_toolkit_example(mod: ModuleType) -> None:
    assert len(mod.load_cases(EXAMPLE)) == 16
    assert len(mod.load_cases(EXAMPLE, split="test")) == 8
