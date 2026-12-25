# Problem 1: an LRU cache that keeps changing

*Part of the [coding set](../README.md)* · 45 minutes · Resembles the reported Anthropic coding round: an LRU cache extended as new constraints are added.

The point isn't the cache. It's whether your first version is clean enough that stages 2 to 4 don't force a rewrite. Read only the stage you're on.

Edit `lru_cache.py`. Run one stage at a time:

```bash
pytest 01_lru_cache -k stage1
```

## Stage 1: a plain LRU cache (15 minutes)

`LRUCache(capacity)` stores up to `capacity` items.

- `put(key, value)` stores a value. If the cache is full, it first removes the least recently used item.
- `get(key)` returns the value, or `None` if it isn't there. A successful `get` counts as a use.
- Putting an existing key replaces its value and counts as a use.
- `len(cache)` is the number of items stored.
- A capacity below 1 raises `ValueError`.

Both operations should be O(1).

## Stage 2: time to live (10 minutes)

Add `ttl_seconds` and `clock` (a function returning the current time in seconds; tests pass a fake).

- An item expires `ttl_seconds` after it was last `put`. A `get` doesn't extend it.
- An expired item acts as missing: `get` returns `None` and removes it.
- When the cache needs room, remove expired items first. Only if it's still full, remove the least recently used.
- With `ttl_seconds=None`, nothing expires.

## Stage 3: limit by weight too (10 minutes)

Add `max_weight` and `weigh` (a function that returns an item's weight, such as `len`).

- The cache keeps both limits: at most `capacity` items and total weight at most `max_weight`.
- Evict least recently used items until both limits hold.
- An item heavier than `max_weight` on its own isn't stored. `put` returns `False` for it and changes nothing. Otherwise `put` returns `True`.
- With `max_weight=None`, only the count limit applies.

## Stage 4: stats (10 minutes)

`stats()` returns a dict with four counts: `hits`, `misses`, `evictions` (removed to make room) and `expirations` (removed because they expired). A `get` on an expired item counts as both a miss and an expiration.

## What the interviewer is watching

- Did you say your approach and its complexity before typing?
- Did you pick a structure (an `OrderedDict`, or a dict plus a doubly linked list) that made stage 2 and 3 small changes?
- Did you write or run a test before saying you were done?
- When the spec was unclear, did you ask or state an assumption?

Reference answer: `../solutions/lru_cache.py`. Try every stage before you open it.
