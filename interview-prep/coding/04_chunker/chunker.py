"""Problem 4: split a document into chunks for retrieval, with exact citations.

Read README.md in this folder for each stage. Build stage 1 first and run:

    pytest 04_chunker -k stage1
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    text: str
    start: int
    end: int
    heading: str | None = None


def chunk(text: str, max_words: int) -> list[Chunk]:
    raise NotImplementedError


def dedupe(chunks: list[Chunk]) -> list[Chunk]:
    raise NotImplementedError
