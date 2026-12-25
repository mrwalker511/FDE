"""Reference solution: parse HL7 v2 ADT messages and build hospital stays."""

from __future__ import annotations

import re
from typing import Any

Message = list[list[str]]


def parse_message(raw: str) -> Message:
    """Split a message into segments, and each segment into fields."""
    segments = [s for s in re.split(r"\r\n|\r|\n", raw.strip()) if s]
    return [segment.split("|") for segment in segments]


def field(message: Message, ref: str) -> str:
    """Return a field or component, such as "PID-3" or "PV1-3.1".

    MSH is special: MSH-1 is the field separator itself, so after splitting on
    "|", MSH-n is at index n - 1. For every other segment, SEG-n is at index n.
    Repeated fields (separated by "~") return the first repetition.
    """
    match = re.fullmatch(r"([A-Z0-9]{3})-(\d+)(?:\.(\d+))?", ref)
    if not match:
        raise ValueError(f"bad field reference: {ref}")
    name, number, component = match.group(1), int(match.group(2)), match.group(3)
    for segment in message:
        if segment[0] != name:
            continue
        if name == "MSH":
            if number == 1:
                return "|"
            index = number - 1
        else:
            index = number
        if index >= len(segment):
            return ""
        value = segment[index]
        if not (name == "MSH" and number == 2):
            value = value.split("~")[0]
        if component is None:
            return value
        parts = value.split("^")
        position = int(component) - 1
        return parts[position] if position < len(parts) else ""
    return ""


def _sort_key(timestamp: str) -> str:
    return timestamp.ljust(14, "0")


def build_stays(raw_messages: list[str]) -> dict[str, list[dict[str, Any]]]:
    parsed: list[Message] = []
    seen_ids: set[str] = set()
    for raw in raw_messages:
        message = parse_message(raw)
        control_id = field(message, "MSH-10")
        if control_id in seen_ids:
            continue
        seen_ids.add(control_id)
        parsed.append(message)

    parsed.sort(
        key=lambda msg: _sort_key(field(msg, "EVN-2"))
    )  # stable: ties keep arrival order

    stays: dict[str, list[dict[str, Any]]] = {}
    for message in parsed:
        event = field(message, "MSH-9.2")
        mrn = field(message, "PID-3.1")
        when = field(message, "EVN-2")
        unit = field(message, "PV1-3.1")
        patient = stays.setdefault(mrn, [])
        current = patient[-1] if patient and patient[-1]["discharged"] is None else None

        if event == "A01":
            patient.append({"admitted": when, "discharged": None, "locations": [unit]})
        elif event == "A02" and current is not None:
            current["locations"].append(unit)
        elif event == "A03" and current is not None:
            current["discharged"] = when
        elif event == "A11" and current is not None:
            patient.pop()
        elif event == "A13" and patient and patient[-1]["discharged"] is not None:
            patient[-1]["discharged"] = None

    return {mrn: s for mrn, s in stays.items() if s}
