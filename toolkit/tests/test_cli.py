from __future__ import annotations

from pathlib import Path

import pytest

from fdekit.cli import load_target, main


def run_denials(denials_dataset: Path, toolkit_dir: Path, *extra: str) -> list[str]:
    target = toolkit_dir / "examples" / "denials" / "target.py"
    return [
        "eval", "run",
        "--dataset", str(denials_dataset),
        "--target", f"{target}:keyword_classify",
        "--scorer", "exact_match",
        *extra,
    ]  # fmt: skip


def test_example_eval_passes_the_ci_gate(
    denials_dataset: Path, toolkit_dir: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    report = tmp_path / "report.md"
    args = run_denials(denials_dataset, toolkit_dir, "--threshold", "0.8")
    code = main([*args, "--trace-dir", str(tmp_path / "runs"), "--report", str(report)])
    assert code == 0
    assert "(PASS), threshold 80%" in capsys.readouterr().out
    assert "## Eval: cases" in report.read_text()
    assert len(list((tmp_path / "runs").glob("*.jsonl"))) == 1


def test_gate_fails_below_threshold(
    denials_dataset: Path, toolkit_dir: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    args = run_denials(denials_dataset, toolkit_dir, "--threshold", "1.0", "--no-trace")
    assert main(args) == 1
    assert "Eval gate failed" in capsys.readouterr().err


def test_split_filter(
    denials_dataset: Path, toolkit_dir: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    args = run_denials(denials_dataset, toolkit_dir, "--split", "test", "--no-trace")
    assert main([*args, "--name", "held-out"]) == 0
    out = capsys.readouterr().out
    assert "## Eval: held-out" in out and "/8)" in out


@pytest.mark.parametrize(
    "extra",
    [["--threshold", "2"], ["--split", "nonexistent"], ["--scorer", "bogus"]],
)
def test_bad_arguments_exit_2(denials_dataset: Path, toolkit_dir: Path, extra: list[str]) -> None:
    assert main([*run_denials(denials_dataset, toolkit_dir, "--no-trace"), *extra]) == 2


def test_load_target_from_module_and_errors(tmp_path: Path) -> None:
    assert load_target("json:dumps")([1]) == "[1]"
    with pytest.raises(ValueError, match="look like"):
        load_target("no_colon")
    with pytest.raises(ValueError, match="not found"):
        load_target(str(tmp_path / "missing.py") + ":f")
    (tmp_path / "t.py").write_text("x = 1\n")
    with pytest.raises(ValueError, match="not callable"):
        load_target(f"{tmp_path / 't.py'}:x")


def test_claude_target_parses_json_with_a_fake_client(
    toolkit_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from fdekit.llm import FakeClient

    module = load_target(f"{toolkit_dir / 'examples/denials/target.py'}:claude_classify")
    fake = FakeClient(replies=['{"label": "wrong_code", "quote": "..."}', "not json"])
    monkeypatch.setitem(module.__globals__, "_client", lambda: fake)
    assert module("letter").output == "wrong_code"
    assert module("letter").output == "not json"
    assert "<letter>\nletter\n</letter>" in fake.calls[0]
