"""Two targets for the denial-letter example: a keyword baseline and a Claude classifier.

The keyword baseline needs no API key, so CI runs the eval gate against it. Swap in
`claude_classify` once you have credentials (`ant auth login`, or set ANTHROPIC_API_KEY):

    uv run fdekit eval run --dataset examples/denials/cases.jsonl \
        --target examples/denials/target.py:claude_classify --scorer exact_match
"""

from __future__ import annotations

import contextlib
import json
from functools import cache
from typing import Any

from fdekit.evals import TargetOutput
from fdekit.llm import ClaudeClient

LABELS = (
    "missing_documentation",
    "not_medically_necessary",
    "wrong_code",
    "out_of_network",
    "eligibility",
    "other",
)

# Checked in order; the first label with a matching phrase wins.
KEYWORDS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("not_medically_necessary", ("medically necessary", "medical policy criteria")),
    ("out_of_network", ("out of network", "out-of-network", "non-participating")),
    ("eligibility", ("eligibility", "not an active member", "terminated")),
    ("wrong_code", ("code", "modifier")),
    ("missing_documentation", ("documentation", "records", "notes", "not attached")),
)


def keyword_classify(letter: str) -> str:
    text = letter.lower()
    for label, phrases in KEYWORDS:
        if any(p in text for p in phrases):
            return label
    return "other"


SYSTEM = (
    "You sort payer denial letters for a clinic's billing team. Reply with JSON only: "
    '{"label": one of ' + ", ".join(LABELS) + ', "quote": the sentence that gives the reason}.'
)


@cache
def _client() -> ClaudeClient:
    return ClaudeClient(effort="low", max_tokens=1024)


def claude_classify(letter: str) -> TargetOutput:
    response = _client().complete(f"<letter>\n{letter}\n</letter>", system=SYSTEM)
    label: Any = response.text
    # On unparseable output keep the raw text: exact_match fails it and the trace keeps it.
    with contextlib.suppress(json.JSONDecodeError, KeyError, TypeError):
        label = json.loads(response.text)["label"]
    return TargetOutput(output=label, cost_usd=response.cost_usd)
