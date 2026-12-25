"""Reference solution: paginated fetch with retries, rate limits, de-duplication and resume."""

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


def _fetch_page(
    fetch: Fetch,
    cursor: str | None,
    max_retries: int,
    sleep: Callable[[float], None],
    base_delay: float,
) -> Page:
    attempt = 0
    while True:
        try:
            return fetch(cursor)
        except RateLimited as exc:
            sleep(exc.retry_after)
        except TransientError:
            if attempt >= max_retries:
                raise
            sleep(base_delay * 2**attempt)
            attempt += 1


def fetch_all(
    fetch: Fetch,
    max_retries: int = 3,
    sleep: Callable[[float], None] = time.sleep,
    base_delay: float = 0.5,
    start_cursor: str | None = None,
    on_page: Callable[[str | None], None] | None = None,
) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    seen: set[Any] = set()
    cursor = start_cursor
    while True:
        page = _fetch_page(fetch, cursor, max_retries, sleep, base_delay)
        for item in page["items"]:
            if item["id"] in seen:
                continue
            seen.add(item["id"])
            items.append(item)
        cursor = page.get("next_cursor")
        if on_page is not None:
            on_page(cursor)
        if cursor is None:
            return items
