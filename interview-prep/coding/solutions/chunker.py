"""Reference solution: split a document into cited chunks for retrieval."""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    text: str
    start: int
    end: int
    heading: str | None = None


def _paragraphs(text: str) -> list[list[tuple[int, int]]]:
    """Each paragraph as a list of (start, end) word spans. Blank lines separate paragraphs."""
    paragraphs: list[list[tuple[int, int]]] = []
    position = 0
    for block in re.split(r"(\n[ \t]*\n)", text):
        if not re.fullmatch(r"\n[ \t]*\n", block):
            words = [
                (position + w.start(), position + w.end())
                for w in re.finditer(r"\S+", block)
            ]
            if words:
                paragraphs.append(words)
        position += len(block)
    return paragraphs


def chunk(text: str, max_words: int) -> list[Chunk]:
    if max_words < 1:
        raise ValueError("max_words must be at least 1")

    chunks: list[Chunk] = []
    current: list[tuple[int, int]] = []
    heading: str | None = None

    def emit(words: list[tuple[int, int]]) -> None:
        start, end = words[0][0], words[-1][1]
        chunks.append(Chunk(text[start:end], start, end, heading))

    def flush() -> None:
        nonlocal current
        if current:
            emit(current)
            current = []

    for words in _paragraphs(text):
        first_word = text[words[0][0] : words[0][1]]
        if first_word.startswith("#"):
            flush()
            start, end = words[0][0], words[-1][1]
            heading = text[start:end].lstrip("#").strip() or None
        if len(words) > max_words:
            flush()
            for i in range(0, len(words), max_words):
                emit(words[i : i + max_words])
            continue
        if len(current) + len(words) > max_words:
            flush()
        current.extend(words)
    flush()
    return chunks


def dedupe(chunks: list[Chunk]) -> list[Chunk]:
    seen: set[str] = set()
    kept: list[Chunk] = []
    for c in chunks:
        key = " ".join(c.text.lower().split())
        if key in seen:
            continue
        seen.add(key)
        kept.append(c)
    return kept
