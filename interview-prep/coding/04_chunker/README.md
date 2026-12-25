# Problem 4: chunk a document with exact citations

*Part of the [coding set](../README.md)* · 40 minutes · The kind of code behind every RAG system, and the part most candidates get subtly wrong: offsets.

A retrieval system has to cite exactly where an answer came from, so every chunk must be an exact slice of the source. That's what makes the verbatim-quote check in [design drill 1](../../system-design/01-payer-policy-rag.md) possible.

Edit `chunker.py`. Run one stage at a time:

```bash
pytest 04_chunker -k stage1
```

Words are runs of non-whitespace characters. Paragraphs are separated by one or more blank lines (a blank line may contain spaces or tabs).

## Stage 1: pack paragraphs under a word limit (20 minutes)

`chunk(text, max_words)` returns a list of `Chunk(text, start, end)`.

- `chunk.text == text[chunk.start:chunk.end]`, always. A chunk starts at its first word and ends at its last word, keeping the original spacing and blank lines in between.
- Pack whole paragraphs into a chunk, in order, while the total stays at or under `max_words`. When the next paragraph won't fit, start a new chunk.
- A paragraph longer than `max_words` on its own is split into pieces of `max_words` words (the last piece may be shorter). Each piece is its own chunk.
- Whitespace-only text gives no chunks. `max_words` below 1 raises `ValueError`.

## Stage 2: headings (10 minutes)

A paragraph whose first word starts with `#` is a heading.

- A heading always starts a new chunk.
- Every chunk gets `heading`: the most recent heading at or before its start, without the `#` marks and surrounding spaces, or `None` before the first heading.

## Stage 3: drop repeated boilerplate (10 minutes)

Policy PDFs repeat the same disclaimer on every page. `dedupe(chunks)` drops any chunk whose text matches an earlier chunk's, ignoring case and differences in whitespace. Keep the first and the original order.

## What the interviewer is watching

- Did you work in offsets from the start, instead of joining strings and trying to find them again later?
- Did you write a check that every chunk is an exact slice, and run it?
- Did you ask what counts as a word or a paragraph, or state your assumption?
- Could you say what you'd change for real tokens instead of words, and for overlap between chunks?

Reference answer: `../solutions/chunker.py`.
