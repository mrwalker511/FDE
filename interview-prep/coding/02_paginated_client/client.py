"""Problem 2: fetch every page from a flaky, rate-limited API.

Read README.md in this folder for each stage. Build stage 1 first and run:

    pytest 02_paginated_client -k stage1
"""

from __future__ import annotations

import time
from collections.abc import Callable
from typing import Any

Page = dict[str, Any]
Fetch = Callable[[str | None], Page]


class TransientError(Exception):
    """A temporary failure worth retrying, like a timeout or a 503."""


class RateLimited(Exception):
    """The server asked us to wait ``retry_after`` seconds."""

    def __init__(self, retry_after: float) -> None:
        super().__init__(f"rate limited, retry after {retry_after}s")
        self.retry_after = retry_after


def fetch_all(
    fetch: Fetch,
    max_retries: int = 3,
    sleep: Callable[[float], None] = time.sleep,
    base_delay: float = 0.5,
    start_cursor: str | None = None,
    on_page: Callable[[str | None], None] | None = None,
) -> list[dict[str, Any]]:
    raise NotImplementedError
