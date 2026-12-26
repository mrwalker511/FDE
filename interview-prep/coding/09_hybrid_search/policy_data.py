"""Synthetic payer policy snippets, a toy embedding, and a small labeled eval set.

The plan, its rules and its numbers are made up for practice. The embedding is a
toy: it maps words to a few hand-picked concepts so you can see why vector search
finds synonyms and misses exact codes. A real system would call an embedding model.
"""

from __future__ import annotations

import re

DOCS = {
    "D1": "Lumbar spine magnetic resonance imaging (CPT 72148) requires precertification.",
    "D2": "Precertification requests get a decision within 7 calendar days, or 72 hours when expedited.",
    "D3": "Physical therapy beyond 20 visits per year needs a progress note from the therapist.",
    "D4": "Claims must be filed within 90 days of the date of service.",
    "D5": "Total knee replacement (CPT 27447) is covered after six weeks of failed conservative therapy.",
    "D6": "Out-of-network providers are paid the plan allowed amount and the member pays the difference.",
    "D7": "A duplicate claim is rejected, so send a corrected claim with frequency code 7 instead.",
    "D8": "Established patient office visits (CPT 99213 and 99214) need no authorization.",
}

# Each concept is one dimension of the toy embedding.
CONCEPTS = {
    "imaging": {"mri", "imaging", "magnetic", "resonance", "scan", "xray"},
    "authorization": {"auth", "authorization", "precertification", "preauthorization", "prior"},
    "deadline": {"deadline", "days", "hours", "within", "long", "late", "filed", "file", "timely"},
    "therapy": {"therapy", "therapist", "pt", "rehab", "visits"},
    "surgery": {"knee", "replacement", "surgery", "joint"},
    "network": {"network", "out", "allowed", "pays", "difference", "balance"},
    "resubmission": {"duplicate", "corrected", "resubmit", "frequency", "rejected"},
    "office": {"office", "established", "visit", "visits", "checkup"},
}


def embed(text: str) -> list[float]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [float(sum(w in vocab for w in words)) for vocab in CONCEPTS.values()]


# query, the documents a reviewer marked relevant
EVAL = [
    ("prior auth for a back mri", {"D1"}),
    ("27447", {"D5"}),
    ("how long do I have to file a claim", {"D4"}),
    ("corrected claim frequency code", {"D7"}),
    ("does 99214 need authorization", {"D8"}),
    ("member pays the difference out of network", {"D6"}),
]
