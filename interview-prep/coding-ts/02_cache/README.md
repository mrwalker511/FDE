# Drill 2: a cache that keeps changing

*Part of the [TypeScript drills](../README.md)* · About 45 minutes as a timed round · Skills: generics, `Map`, injected clocks, Promises ([TS1](../../../course/typescript/ts1-for-python-developers.md), [TS4](../../../course/typescript/ts4-mcp-server.md)) · The TypeScript twin of [Python problem 1](../../coding/01_lru_cache/README.md)

The NPI Registry is slow and rate-limited, so the provider lookup server needs a cache in front of it. As in the Python version, the point is whether your first version makes the later stages small changes.

Edit `cache.ts`. Run one stage at a time:

```bash
npx vitest run 02_cache -t stage1
```

## Stage 1: a plain LRU cache (about 15 minutes)

`new LruCache<V>({ capacity })` stores up to `capacity` entries by string key.

- `set(key, value)` stores a value, evicting the least recently used entry when it's over capacity. Setting an existing key replaces it and counts as a use.
- `get(key)` returns the value or `undefined`, and counts as a use. Falsy values such as `0` are values, not misses.
- `delete(key)` returns whether something was removed. `size` is the number stored.
- A capacity that isn't a whole number of at least 1 throws `RangeError`.

Both `get` and `set` should be O(1). Hint: a JavaScript `Map` remembers insertion order.

## Stage 2: time to live (about 10 minutes)

Add `ttlMs` and `now` (a function returning milliseconds; tests pass a fake). An entry expires `ttlMs` after it was last set, and `get` doesn't extend it. An expired entry acts as missing. When the cache is over capacity, drop expired entries before evicting live ones.

## Stage 3: an eviction hook (about 5 minutes)

Add `onEvict(key, value)`, called for each entry removed to make room. It isn't called when an entry is replaced, deleted or expires.

## Stage 4: one load per key (about 15 minutes)

`getOrLoad(key, loader)` returns the cached value, or calls `loader()` and caches what it resolves to. If three callers ask for the same missing key at once, `loader` runs once and all three get its result. A load that rejects is not cached, so the next call tries again.

## What the interviewer is watching

- Did you say why a `Map` gives O(1) LRU, and what `get` has to do to move a key to the end?
- In stage 4, did you store the *Promise* while the load runs, not just the value after?
- Did you clean up the in-flight entry on failure as well as success?
- Could you say what would change if two server instances each had their own cache?

Reference answer: `../solutions/cache.ts`.
