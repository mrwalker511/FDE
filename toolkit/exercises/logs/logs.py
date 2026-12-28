"""Week 2 exercise: structured logs with a correlation ID.

Write three things:

1. `correlation(correlation_id=None)`: a context manager that sets the current correlation
   ID for everything inside the `with` block and yields it. With no argument, it makes a new
   random ID (`uuid.uuid4().hex` is fine). When the block ends, the previous ID (or None)
   comes back, so blocks can nest. Use a `contextvars.ContextVar`, which also keeps
   concurrent requests in threads and asyncio tasks apart.
2. `current_correlation_id()`: the ID set by the innermost open `correlation` block, or None.
3. `get_logger(name, stream=None, level=logging.INFO)`: a `logging.Logger` that writes one
   JSON object per line to `stream` (stderr when None). Each object has `time` (ISO 8601,
   UTC), `level`, `logger`, `message` and `correlation_id` (null outside a block). Extra
   fields passed as `log.info("msg", extra={"fields": {"case_id": "d-001"}})` are added at
   the top level. Calling `get_logger` again with the same name must not make each line
   print twice, and its lines must not also go to the root logger.

Run the tests from toolkit/:  uv run pytest exercises/logs
"""

from __future__ import annotations

import logging
from collections.abc import Iterator
from contextlib import contextmanager
from typing import IO


@contextmanager
def correlation(correlation_id: str | None = None) -> Iterator[str]:
    raise NotImplementedError("write correlation")
    yield ""  # pragma: no cover


def current_correlation_id() -> str | None:
    raise NotImplementedError("write current_correlation_id")


def get_logger(
    name: str, *, stream: IO[str] | None = None, level: int = logging.INFO
) -> logging.Logger:
    raise NotImplementedError("write get_logger")
