"""Command line: `fdekit eval run` scores a target on a dataset and exits 1 below threshold.

Example, as CI runs it:

    fdekit eval run \
        --dataset examples/denials/cases.jsonl \
        --target examples/denials/target.py:keyword_classify \
        --scorer exact_match --threshold 0.8 --report eval-report.md
"""

from __future__ import annotations

import argparse
import importlib
import importlib.util
import sys
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any

from fdekit.evals.dataset import load_cases
from fdekit.evals.report import build_report
from fdekit.evals.runner import run_eval
from fdekit.evals.scorers import get_scorer


def load_target(spec: str) -> Callable[[Any], Any]:
    """Load `path/to/file.py:func` or `package.module:func`."""
    location, sep, attr = spec.rpartition(":")
    if not sep or not location or not attr:
        raise ValueError(f"target must look like file.py:func or module:func, got {spec!r}")
    if location.endswith(".py"):
        path = Path(location).resolve()
        if not path.is_file():
            raise ValueError(f"target file not found: {location}")
        module_spec = importlib.util.spec_from_file_location(f"fdekit_target_{path.stem}", path)
        if module_spec is None or module_spec.loader is None:
            raise ValueError(f"cannot import {location}")
        module = importlib.util.module_from_spec(module_spec)
        module_spec.loader.exec_module(module)
    else:
        module = importlib.import_module(location)
    target = getattr(module, attr, None)
    if not callable(target):
        raise ValueError(f"{attr!r} in {location} is not callable")
    return target  # type: ignore[no-any-return]


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="fdekit", description="FDE toolkit")
    sub = parser.add_subparsers(dest="command", required=True)
    eval_parser = sub.add_parser("eval", help="run evals")
    eval_sub = eval_parser.add_subparsers(dest="eval_command", required=True)
    run = eval_sub.add_parser("run", help="score a target on a dataset")
    run.add_argument("--dataset", required=True, help="JSONL file of cases")
    run.add_argument("--target", required=True, help="file.py:func or module:func")
    run.add_argument(
        "--scorer", action="append", required=True, help="repeatable, e.g. field_match:label"
    )
    run.add_argument("--threshold", type=float, default=None, help="minimum pass rate, 0 to 1")
    run.add_argument("--split", default=None, help="only run cases in this split, e.g. test")
    run.add_argument("--name", default=None, help="run name for the report and trace file")
    run.add_argument("--trace-dir", default="runs", help="where to save the run trace")
    run.add_argument("--no-trace", action="store_true", help="don't save a trace")
    run.add_argument("--report", default=None, help="also write the markdown table here")
    run.add_argument("--concurrency", type=int, default=4)
    return parser


def _eval_run(args: argparse.Namespace) -> int:
    try:
        cases = load_cases(args.dataset, split=args.split)
        target = load_target(args.target)
        scorers = [get_scorer(s) for s in args.scorer]
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if not cases:
        print("error: no cases to run", file=sys.stderr)
        return 2
    if args.threshold is not None and not 0 <= args.threshold <= 1:
        print("error: --threshold must be between 0 and 1", file=sys.stderr)
        return 2
    name = args.name or Path(args.dataset).stem
    results = run_eval(
        cases,
        target,
        scorers,
        concurrency=args.concurrency,
        trace_dir=None if args.no_trace else args.trace_dir,
        run_name=name,
    )
    report = build_report(results, name=name)
    markdown = report.to_markdown(threshold=args.threshold)
    print(markdown)
    if args.report:
        Path(args.report).write_text(markdown + "\n", encoding="utf-8")
    if args.threshold is not None and not report.meets(args.threshold):
        print(
            f"Eval gate failed: {report.pass_rate:.1%} is below {args.threshold:.0%}",
            file=sys.stderr,
        )
        return 1
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    if args.command == "eval" and args.eval_command == "run":
        return _eval_run(args)
    return 2  # pragma: no cover - argparse requires a subcommand


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
