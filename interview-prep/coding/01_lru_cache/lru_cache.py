"""Problem 1: an LRU cache that grows new requirements.

Read README.md in this folder for each stage. Build stage 1 first and run:

    pytest 01_lru_cache -k stage1
"""

from __future__ import annotations

import time
from collections.abc import Callable, Hashable
from typing import Any


class LRUCache:
    def __init__(
        self,
        capacity: int,
        ttl_seconds: float | None = None,
        clock: Callable[[], float] = time.monotonic,
        max_weight: float | None = None,
        weigh: Callable[[Any], float] | None = None,
    ) -> None:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    def get(self, key: Hashable) -> Any:
        raise NotImplementedError

    def put(self, key: Hashable, value: Any) -> bool:
        raise NotImplementedError

    def stats(self) -> dict[str, int]:
        raise NotImplementedError
