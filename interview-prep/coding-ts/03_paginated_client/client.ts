// Drill 3: fetch every page from a flaky API. Read the README one stage at a time.

export interface Item {
  id: string;
  [field: string]: unknown;
}
export interface Page {
  items: Item[];
  nextCursor: string | null;
}
export type FetchPage = (cursor: string | null) => Promise<Page>;

export class TransientError extends Error {
  override name = "TransientError";
}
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
  sleep?: (ms: number) => Promise<void>;
  startCursor?: string | null;
  onPage?: (nextCursor: string | null) => void;
}

export async function fetchAll(fetchPage: FetchPage, options: Options = {}): Promise<Item[]> {
  void fetchPage;
  void options;
  throw new Error("not implemented");
}

// Stage 4: an async generator. Leave it until then.
export async function* items(fetchPage: FetchPage, options: Options = {}): AsyncGenerator<Item> {
  void fetchPage;
  void options;
  throw new Error("not implemented");
}
