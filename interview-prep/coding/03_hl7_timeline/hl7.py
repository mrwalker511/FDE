"""Problem 3: turn HL7 v2 ADT messages into hospital stays.

Read README.md in this folder for each stage. Build stage 1 first and run:

    pytest 03_hl7_timeline -k stage1
"""

from __future__ import annotations

from typing import Any

Message = list[list[str]]


def parse_message(raw: str) -> Message:
    raise NotImplementedError


def field(message: Message, ref: str) -> str:
    raise NotImplementedError


def build_stays(raw_messages: list[str]) -> dict[str, list[dict[str, Any]]]:
    raise NotImplementedError
