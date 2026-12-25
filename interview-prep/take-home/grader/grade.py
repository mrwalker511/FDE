"""Grade take-home predictions against labels.

Usage:
    python grader/grade.py predictions_dev.jsonl --cases data/dev_cases.jsonl --labels data/dev_labels.jsonl
    python grader/grade.py predictions_test.jsonl --cases data/test_cases.jsonl --labels grader/test_labels.jsonl

Standard library only. Prints a results table and exits with 1 if any bar is missed.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

BARS = {
    "ready_accuracy": 0.85,
    "gap_recall": 0.90,
    "citation_validity": 1.00,
}


def read_jsonl(path: Path) -> dict[str, dict]:
    rows = {}
    for line in path.read_text().splitlines():
        if line.strip():
            row = json.loads(line)
            rows[row["case_id"]] = row
    return rows


def normalize(text: str) -> str:
    return " ".join(text.split()).lower()


def grade(predictions: dict, cases: dict, labels: dict) -> dict:
    ready_right = 0
    criteria_right = criteria_total = 0
    gaps_found = gaps_total = 0
    cites_valid = cites_total = 0
    unsupported = 0
    missing_cases = []
    misses = []

    for case_id, label in labels.items():
        pred = predictions.get(case_id)
        if pred is None:
            missing_cases.append(case_id)
            gaps_total += sum(1 for met in label["criteria"].values() if not met)
            criteria_total += len(label["criteria"])
            continue
        notes = {n["note_id"]: normalize(n["text"]) for n in cases[case_id]["notes"]}

        if bool(pred.get("ready")) == label["ready"]:
            ready_right += 1
        else:
            misses.append(f"{case_id}: ready should be {label['ready']}")

        for cid, truth in label["criteria"].items():
            p = pred.get("criteria", {}).get(cid, {})
            said_met = bool(p.get("met"))
            criteria_total += 1
            if said_met == truth:
                criteria_right += 1
            else:
                misses.append(f"{case_id} {cid}: met should be {truth}")
            if not truth:
                gaps_total += 1
                gaps_found += not said_met
            evidence = p.get("evidence", []) or []
            if said_met and not evidence:
                unsupported += 1
            for ev in evidence:
                cites_total += 1
                note = notes.get(ev.get("note_id", ""))
                quote = normalize(ev.get("quote", ""))
                if note is not None and quote and quote in note:
                    cites_valid += 1
                else:
                    misses.append(
                        f"{case_id} {cid}: citation doesn't match note {ev.get('note_id')!r}"
                    )

    n = len(labels)
    results = {
        "cases": n,
        "missing_predictions": missing_cases,
        "ready_accuracy": ready_right / n if n else 0.0,
        "criterion_accuracy": criteria_right / criteria_total
        if criteria_total
        else 0.0,
        "gap_recall": gaps_found / gaps_total if gaps_total else 1.0,
        "citation_validity": cites_valid / cites_total if cites_total else 0.0,
        "met_without_evidence": unsupported,
        "misses": misses,
    }
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("predictions", type=Path)
    parser.add_argument("--cases", type=Path, required=True)
    parser.add_argument("--labels", type=Path, required=True)
    parser.add_argument(
        "--show-misses",
        action="store_true",
        help="list every wrong criterion and bad citation",
    )
    args = parser.parse_args(argv)

    r = grade(
        read_jsonl(args.predictions), read_jsonl(args.cases), read_jsonl(args.labels)
    )

    def row(name: str, value: float) -> str:
        bar = BARS.get(name)
        verdict = (
            ""
            if bar is None
            else (" PASS" if value >= bar else f" FAIL (bar {bar:.0%})")
        )
        return f"| {name:<20} | {value:6.1%}{verdict} |"

    print(f"| {'cases':<20} | {r['cases']:>6} |")
    for name in (
        "ready_accuracy",
        "criterion_accuracy",
        "gap_recall",
        "citation_validity",
    ):
        print(row(name, r[name]))
    print(
        f"| {'met_without_evidence':<20} | {r['met_without_evidence']:>6}{' FAIL' if r['met_without_evidence'] else ' PASS'} |"
    )
    if r["missing_predictions"]:
        print(f"Missing predictions for: {', '.join(r['missing_predictions'])}")
    if args.show_misses:
        for miss in r["misses"]:
            print(f"  - {miss}")

    passed = (
        all(r[k] >= bar for k, bar in BARS.items())
        and not r["met_without_evidence"]
        and not r["missing_predictions"]
    )
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
