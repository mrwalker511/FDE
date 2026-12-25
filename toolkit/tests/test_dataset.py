from __future__ import annotations

from pathlib import Path

import pytest

from fdekit.evals.dataset import DatasetError, load_cases


def write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "cases.jsonl"
    path.write_text(text, encoding="utf-8")
    return path


def test_loads_cases_and_skips_comments_and_blanks(tmp_path: Path) -> None:
    path = write(
        tmp_path,
        '// a comment\n\n{"id": 1, "input": "a", "expected": "x", "tags": ["t"]}\n'
        '{"id": "2", "input": {"q": 1}, "split": "test", "metadata": {"src": "s"}}\n',
    )
    cases = load_cases(path)
    assert [c.id for c in cases] == ["1", "2"]
    assert cases[0].tags == ("t",) and cases[0].split == "dev"
    assert cases[1].input == {"q": 1} and cases[1].expected is None
    assert cases[1].metadata == {"src": "s"}


def test_filters_by_split(tmp_path: Path) -> None:
    path = write(tmp_path, '{"id": "a", "input": 1}\n{"id": "b", "input": 2, "split": "test"}\n')
    assert [c.id for c in load_cases(path, split="test")] == ["b"]


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("{not json}\n", "invalid JSON"),
        ('{"input": 1}\n', "needs an 'id'"),
        ("[1, 2]\n", "needs an 'id'"),
        ('{"id": "a", "input": 1}\n{"id": "a", "input": 2}\n', "duplicate"),
    ],
)
def test_rejects_bad_rows(tmp_path: Path, text: str, message: str) -> None:
    with pytest.raises(DatasetError, match=message):
        load_cases(write(tmp_path, text))


def test_example_dataset_has_a_held_out_split(denials_dataset: Path) -> None:
    cases = load_cases(denials_dataset)
    assert len(cases) == 16
    assert len(load_cases(denials_dataset, split="test")) == 8
