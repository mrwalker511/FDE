import pytest


@pytest.fixture
def m(load):
    return load(__file__, "lru_cache")


class Clock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


# Stage 1: a plain LRU cache


def test_stage1_get_missing_returns_none(m):
    assert m.LRUCache(2).get("a") is None


def test_stage1_put_then_get(m):
    cache = m.LRUCache(2)
    cache.put("a", 1)
    assert cache.get("a") == 1


def test_stage1_evicts_least_recently_used(m):
    cache = m.LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")  # a is now most recent
    cache.put("c", 3)
    assert cache.get("b") is None
    assert cache.get("a") == 1
    assert cache.get("c") == 3


def test_stage1_overwrite_updates_value_and_recency(m):
    cache = m.LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 10)
    cache.put("c", 3)
    assert cache.get("a") == 10
    assert cache.get("b") is None


def test_stage1_len(m):
    cache = m.LRUCache(3)
    for key in "abcd":
        cache.put(key, key)
    assert len(cache) == 3


def test_stage1_rejects_bad_capacity(m):
    with pytest.raises(ValueError):
        m.LRUCache(0)


# Stage 2: time to live


def test_stage2_entry_expires(m):
    clock = Clock()
    cache = m.LRUCache(2, ttl_seconds=10, clock=clock)
    cache.put("a", 1)
    clock.now = 9.9
    assert cache.get("a") == 1
    clock.now = 10
    assert cache.get("a") is None
    assert len(cache) == 0


def test_stage2_put_refreshes_expiry(m):
    clock = Clock()
    cache = m.LRUCache(2, ttl_seconds=10, clock=clock)
    cache.put("a", 1)
    clock.now = 8
    cache.put("a", 2)
    clock.now = 15
    assert cache.get("a") == 2


def test_stage2_expired_entries_go_before_lru(m):
    clock = Clock()
    cache = m.LRUCache(2, ttl_seconds=10, clock=clock)
    cache.put("old", 1)
    clock.now = 5
    cache.put("fresh", 2)
    cache.get("old")  # old is most recently used, but expires first
    clock.now = 12
    cache.put("new", 3)
    assert cache.get("fresh") == 2
    assert cache.get("new") == 3


# Stage 3: limit by weight as well as count


def test_stage3_evicts_until_under_weight(m):
    cache = m.LRUCache(10, max_weight=10, weigh=len)
    assert cache.put("a", "xxxx") is True
    cache.put("b", "xxxx")
    cache.put("c", "xxxx")  # total 12 > 10, so a goes
    assert cache.get("a") is None
    assert cache.get("b") == "xxxx"
    assert cache.get("c") == "xxxx"


def test_stage3_rejects_item_heavier_than_limit(m):
    cache = m.LRUCache(10, max_weight=5, weigh=len)
    cache.put("a", "xx")
    assert cache.put("big", "xxxxxx") is False
    assert cache.get("big") is None
    assert cache.get("a") == "xx"


def test_stage3_overwrite_counts_new_weight_only(m):
    cache = m.LRUCache(10, max_weight=6, weigh=len)
    cache.put("a", "xxxx")
    cache.put("a", "xx")
    cache.put("b", "xxxx")
    assert cache.get("a") == "xx"
    assert cache.get("b") == "xxxx"


# Stage 4: stats


def test_stage4_stats(m):
    clock = Clock()
    cache = m.LRUCache(2, ttl_seconds=10, clock=clock)
    cache.put("a", 1)
    cache.get("a")
    cache.get("zzz")
    cache.put("b", 2)
    cache.put("c", 3)  # evicts a
    clock.now = 20
    cache.get("b")  # expired
    assert cache.stats() == {"hits": 1, "misses": 2, "evictions": 1, "expirations": 1}
