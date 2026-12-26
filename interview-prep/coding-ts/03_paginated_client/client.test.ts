import { describe, expect, it } from "vitest";
import { load } from "../load.ts";

const m = await load<typeof import("../solutions/client.ts")>(import.meta.url, "client.ts");
const { fetchAll, items, TransientError, RateLimited } = m;
type Page = import("../solutions/client.ts").Page;

/** A fake API: pages by cursor, plus a script of errors to throw before a page succeeds. */
function api(pages: Record<string, Page>, errors: Record<string, Error[]> = {}) {
  const calls: (string | null)[] = [];
  const fetchPage = async (cursor: string | null) => {
    calls.push(cursor);
    const key = cursor ?? "start";
    const queue = errors[key];
    if (queue?.length) throw queue.shift();
    const page = pages[key];
    if (!page) throw new Error(`no page ${key}`);
    return page;
  };
  return { fetchPage, calls };
}
const fakeSleep = () => {
  const waits: number[] = [];
  return { waits, sleep: async (ms: number) => void waits.push(ms) };
};
const PAGES: Record<string, Page> = {
  start: { items: [{ id: "1" }, { id: "2" }], nextCursor: "p2" },
  p2: { items: [{ id: "3" }], nextCursor: "p3" },
  p3: { items: [{ id: "4" }], nextCursor: null },
};

describe("stage1", () => {
  it("follows the cursor to the end", async () => {
    const { fetchPage, calls } = api(PAGES);
    expect((await fetchAll(fetchPage)).map((i) => i.id)).toEqual(["1", "2", "3", "4"]);
    expect(calls).toEqual([null, "p2", "p3"]);
  });
  it("handles a single empty page", async () => {
    const { fetchPage } = api({ start: { items: [], nextCursor: null } });
    expect(await fetchAll(fetchPage)).toEqual([]);
  });
});

describe("stage2", () => {
  it("retries transient errors with doubling waits, counted per page", async () => {
    const { fetchPage, calls } = api(PAGES, {
      p2: [new TransientError("timeout"), new TransientError("502")],
      p3: [new TransientError("timeout")],
    });
    const { waits, sleep } = fakeSleep();
    const all = await fetchAll(fetchPage, { maxRetries: 2, baseDelayMs: 100, sleep });
    expect(all).toHaveLength(4);
    expect(waits).toEqual([100, 200, 100]);
    expect(calls).toEqual([null, "p2", "p2", "p2", "p3", "p3"]);
  });
  it("gives up after maxRetries and throws the last error", async () => {
    const { fetchPage } = api(PAGES, { start: [new TransientError("a"), new TransientError("b"), new TransientError("c")] });
    const { sleep } = fakeSleep();
    await expect(fetchAll(fetchPage, { maxRetries: 2, sleep })).rejects.toThrow("c");
  });
  it("doesn't retry other errors", async () => {
    const { fetchPage, calls } = api(PAGES, { start: [new Error("401 bad key")] });
    const { sleep } = fakeSleep();
    await expect(fetchAll(fetchPage, { sleep })).rejects.toThrow("401");
    expect(calls).toHaveLength(1);
  });
});

describe("stage3", () => {
  it("waits exactly retryAfterMs, without using up retries", async () => {
    const { fetchPage } = api(PAGES, { p2: [new RateLimited(1500), new RateLimited(1500), new RateLimited(1500), new TransientError("x")] });
    const { waits, sleep } = fakeSleep();
    expect(await fetchAll(fetchPage, { maxRetries: 1, baseDelayMs: 10, sleep })).toHaveLength(4);
    expect(waits).toEqual([1500, 1500, 1500, 10]);
  });
});

describe("stage4", () => {
  it("drops repeated ids, keeping the first", async () => {
    const { fetchPage } = api({
      start: { items: [{ id: "1", v: "first" }, { id: "2" }], nextCursor: "p2" },
      p2: { items: [{ id: "1", v: "again" }, { id: "3" }], nextCursor: null },
    });
    const all = await fetchAll(fetchPage);
    expect(all.map((i) => i.id)).toEqual(["1", "2", "3"]);
    expect(all[0]?.["v"]).toBe("first");
  });
  it("reports progress and can resume", async () => {
    const seen: (string | null)[] = [];
    const { fetchPage, calls } = api(PAGES);
    const all = await fetchAll(fetchPage, { startCursor: "p2", onPage: (c) => seen.push(c) });
    expect(all.map((i) => i.id)).toEqual(["3", "4"]);
    expect(calls).toEqual(["p2", "p3"]);
    expect(seen).toEqual(["p3", null]);
  });
  it("stops fetching when the caller stops reading", async () => {
    const { fetchPage, calls } = api(PAGES);
    const got: string[] = [];
    for await (const item of items(fetchPage)) {
      got.push(item.id);
      if (got.length === 2) break;
    }
    expect(got).toEqual(["1", "2"]);
    expect(calls).toEqual([null]); // page 2 was never requested
  });
});
