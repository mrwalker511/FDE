"""Reference solution: LRU cache with TTL, weights and stats (all four stages)."""

from __future__ import annotations

import time
from collections import OrderedDict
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
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self.ttl = ttl_seconds
        self.clock = clock
        self.max_weight = max_weight
        self.weigh = weigh or (lambda _value: 1)
        # key -> (value, expires_at or None, weight)
        self._data: OrderedDict[Hashable, tuple[Any, float | None, float]] = (
            OrderedDict()
        )
        self._weight = 0.0
        self._stats = {"hits": 0, "misses": 0, "evictions": 0, "expirations": 0}

    def __len__(self) -> int:
        return len(self._data)

    def _expired(self, expires_at: float | None) -> bool:
        return expires_at is not None and self.clock() >= expires_at

    def _remove(self, key: Hashable) -> None:
        _value, _exp, weight = self._data.pop(key)
        self._weight -= weight

    def _drop_expired(self) -> None:
        for key in [k for k, (_v, exp, _w) in self._data.items() if self._expired(exp)]:
            self._remove(key)
            self._stats["expirations"] += 1

    def get(self, key: Hashable) -> Any:
        entry = self._data.get(key)
        if entry is None:
            self._stats["misses"] += 1
            return None
        value, expires_at, _weight = entry
        if self._expired(expires_at):
            self._remove(key)
            self._stats["expirations"] += 1
            self._stats["misses"] += 1
            return None
        self._data.move_to_end(key)
        self._stats["hits"] += 1
        return value

    def put(self, key: Hashable, value: Any) -> bool:
        weight = self.weigh(value)
        if self.max_weight is not None and weight > self.max_weight:
            return False
        if key in self._data:
            self._remove(key)
        expires_at = None if self.ttl is None else self.clock() + self.ttl
        self._data[key] = (value, expires_at, weight)
        self._weight += weight
        if self._over_limit():
            self._drop_expired()
        while self._over_limit():
            oldest = next(iter(self._data))
            self._remove(oldest)
            self._stats["evictions"] += 1
        return True

    def _over_limit(self) -> bool:
        if len(self._data) > self.capacity:
            return True
        return self.max_weight is not None and self._weight > self.max_weight

    def stats(self) -> dict[str, int]:
        return dict(self._stats)
