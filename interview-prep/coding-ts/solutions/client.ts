/** Reference answer for drill 3. Read it only after your own version passes. */

export interface Item {
  id: string;
  [field: string]: unknown;
}
export interface Page {
  items: Item[];
  nextCursor: string | null;
}
export type FetchPage = (cursor: string | null) => Promise<Page>;

/** Worth retrying: a timeout, a 5xx. */
export class TransientError extends Error {
  override name = "TransientError";
}
/** The API said slow down, and for how long. */
export class RateLimited extends Error {
  override name = "RateLimited";
  readonly retryAfterMs: number;
  constructor(retryAfterMs: number) {
    super(`rate limited, retry after ${retryAfterMs} ms`);
    this.retryAfterMs = retryAfterMs;
  }
}

export interface Options {
  maxRetries?: number;
  baseDelayMs?: number;
  /** Tests pass a fake that resolves at once and records the delays. */
  sleep?: (ms: number) => Promise<void>;
  startCursor?: string | null;
  onPage?: (nextCursor: string | null) => void;
}

const realSleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

/** Get one page reliably. Keeping this apart from the walk is what keeps stages 2 to 4 small. */
async function fetchWithRetry(fetchPage: FetchPage, cursor: string | null, o: Required<Omit<Options, "startCursor" | "onPage">>): Promise<Page> {
  let retries = 0;
  for (;;) {
    try {
      return await fetchPage(cursor);
    } catch (error) {
      if (error instanceof RateLimited) {
        await o.sleep(error.retryAfterMs); // rate limits don't use up retries
      } else if (error instanceof TransientError && retries < o.maxRetries) {
        await o.sleep(o.baseDelayMs * 2 ** retries);
        retries++;
      } else {
        throw error;
      }
    }
  }
}

/** Stage 4: yield items page by page. A caller that stops early stops the fetching too. */
export async function* items(fetchPage: FetchPage, options: Options = {}): AsyncGenerator<Item> {
  const o = { maxRetries: options.maxRetries ?? 3, baseDelayMs: options.baseDelayMs ?? 100, sleep: options.sleep ?? realSleep };
  const seen = new Set<string>();
  let cursor = options.startCursor ?? null;
  do {
    const page = await fetchWithRetry(fetchPage, cursor, o);
    for (const item of page.items) {
      if (seen.has(item.id)) continue;
      seen.add(item.id);
      yield item;
    }
    options.onPage?.(page.nextCursor);
    cursor = page.nextCursor;
  } while (cursor !== null);
}

/** Stages 1 to 3: every item from every page, in order. */
export async function fetchAll(fetchPage: FetchPage, options: Options = {}): Promise<Item[]> {
  const all: Item[] = [];
  for await (const item of items(fetchPage, options)) all.push(item);
  return all;
}
