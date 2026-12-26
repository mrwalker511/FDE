import { describe, expect, it } from "vitest";
import { load } from "../load.ts";

const { LruCache } = await load<typeof import("../solutions/cache.ts")>(import.meta.url, "cache.ts");

describe("stage1", () => {
  it("evicts the least recently used entry", () => {
    const cache = new LruCache<number>({ capacity: 2 });
    cache.set("a", 1);
    cache.set("b", 2);
    expect(cache.get("a")).toBe(1); // a is now the most recent
    cache.set("c", 3);
    expect(cache.get("b")).toBeUndefined();
    expect(cache.get("a")).toBe(1);
    expect(cache.get("c")).toBe(3);
    expect(cache.size).toBe(2);
  });
  it("replacing a key counts as a use and doesn't grow the cache", () => {
    const cache = new LruCache<string>({ capacity: 2 });
    cache.set("a", "1");
    cache.set("b", "2");
    cache.set("a", "one");
    cache.set("c", "3");
    expect(cache.get("a")).toBe("one");
    expect(cache.get("b")).toBeUndefined();
  });
  it("deletes, and rejects a bad capacity", () => {
    const cache = new LruCache<number>({ capacity: 1 });
    cache.set("a", 1);
    expect(cache.delete("a")).toBe(true);
    expect(cache.delete("a")).toBe(false);
    expect(() => new LruCache<number>({ capacity: 0 })).toThrow(RangeError);
    expect(() => new LruCache<number>({ capacity: 1.5 })).toThrow(RangeError);
  });
  it("stores falsy values", () => {
    const cache = new LruCache<number>({ capacity: 2 });
    cache.set("zero", 0);
    expect(cache.get("zero")).toBe(0);
  });
});

describe("stage2", () => {
  it("expires entries ttlMs after they were set, and get doesn't extend them", () => {
    let t = 1000;
    const cache = new LruCache<number>({ capacity: 3, ttlMs: 100, now: () => t });
    cache.set("a", 1);
    t = 1050;
    expect(cache.get("a")).toBe(1);
    t = 1100;
    expect(cache.get("a")).toBeUndefined();
    expect(cache.size).toBe(0);
  });
  it("drops expired entries before evicting live ones", () => {
    let t = 0;
    const evicted: string[] = [];
    const cache = new LruCache<number>({ capacity: 2, ttlMs: 100, now: () => t, onEvict: (k) => evicted.push(k) });
    cache.set("old", 1);
    t = 50;
    cache.set("live", 2);
    t = 120; // "old" has expired, "live" hasn't
    cache.set("new", 3);
    expect(cache.get("live")).toBe(2);
    expect(cache.get("new")).toBe(3);
    expect(evicted).toEqual([]); // expiry isn't eviction
  });
});

describe("stage3", () => {
  it("calls onEvict with each entry removed to make room", () => {
    const evicted: [string, number][] = [];
    const cache = new LruCache<number>({ capacity: 1, onEvict: (k, v) => evicted.push([k, v]) });
    cache.set("a", 1);
    cache.set("b", 2);
    cache.set("b", 3); // replacing isn't evicting
    cache.delete("b"); // deleting isn't evicting
    expect(evicted).toEqual([["a", 1]]);
  });
});

describe("stage4", () => {
  it("shares one load between concurrent callers", async () => {
    const cache = new LruCache<string>({ capacity: 10 });
    let calls = 0;
    const loader = async () => {
      calls++;
      await new Promise((r) => setTimeout(r, 5));
      return "provider";
    };
    const results = await Promise.all([1, 2, 3].map(() => cache.getOrLoad("npi", loader)));
    expect(results).toEqual(["provider", "provider", "provider"]);
    expect(calls).toBe(1);
    expect(await cache.getOrLoad("npi", loader)).toBe("provider");
    expect(calls).toBe(1); // now it's cached
  });
  it("doesn't cache a failed load, so the next call retries", async () => {
    const cache = new LruCache<string>({ capacity: 10 });
    let calls = 0;
    const flaky = async () => {
      calls++;
      if (calls === 1) throw new Error("registry down");
      return "ok";
    };
    await expect(cache.getOrLoad("k", flaky)).rejects.toThrow("registry down");
    expect(await cache.getOrLoad("k", flaky)).toBe("ok");
    expect(calls).toBe(2);
  });
});
