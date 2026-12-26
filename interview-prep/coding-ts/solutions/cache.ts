/** Reference answer for drill 2. Read it only after your own version passes. */

export interface CacheOptions<V> {
  capacity: number;
  /** Milliseconds an entry lives after it was last set. Undefined means forever. */
  ttlMs?: number;
  /** Returns the current time in milliseconds. Tests pass a fake. */
  now?: () => number;
  /** Called with each entry removed to make room (not on expiry or delete). */
  onEvict?: (key: string, value: V) => void;
}

interface Entry<V> {
  value: V;
  expiresAt: number;
}

export class LruCache<V> {
  // A Map keeps insertion order, so the first key is the least recently used.
  private readonly entries = new Map<string, Entry<V>>();
  private readonly inFlight = new Map<string, Promise<V>>();
  private readonly capacity: number;
  private readonly ttlMs: number;
  private readonly now: () => number;
  private readonly onEvict: ((key: string, value: V) => void) | undefined;

  constructor(options: CacheOptions<V>) {
    if (!Number.isInteger(options.capacity) || options.capacity < 1) {
      throw new RangeError("capacity must be a whole number, 1 or more");
    }
    this.capacity = options.capacity;
    this.ttlMs = options.ttlMs ?? Infinity;
    this.now = options.now ?? Date.now;
    this.onEvict = options.onEvict;
  }

  get size(): number {
    return this.entries.size;
  }

  get(key: string): V | undefined {
    const entry = this.entries.get(key);
    if (!entry) return undefined;
    this.entries.delete(key);
    if (entry.expiresAt <= this.now()) return undefined;
    this.entries.set(key, entry); // move to the most recently used end
    return entry.value;
  }

  set(key: string, value: V): void {
    this.entries.delete(key);
    this.entries.set(key, { value, expiresAt: this.now() + this.ttlMs });
    if (this.entries.size <= this.capacity) return;
    // Drop expired entries first, then the least recently used.
    for (const [k, e] of this.entries) if (e.expiresAt <= this.now()) this.entries.delete(k);
    while (this.entries.size > this.capacity) {
      const [oldKey, oldEntry] = this.entries.entries().next().value as [string, Entry<V>];
      this.entries.delete(oldKey);
      this.onEvict?.(oldKey, oldEntry.value);
    }
  }

  delete(key: string): boolean {
    return this.entries.delete(key);
  }

  /**
   * Return the cached value, or load it once. Concurrent calls for the same key share one
   * load, so ten requests for one provider make one API call. A failed load is not cached.
   */
  async getOrLoad(key: string, loader: () => Promise<V>): Promise<V> {
    const hit = this.get(key);
    if (hit !== undefined) return hit;
    const pending = this.inFlight.get(key);
    if (pending) return pending;
    const load = loader()
      .then((value) => {
        this.set(key, value);
        return value;
      })
      .finally(() => this.inFlight.delete(key));
    this.inFlight.set(key, load);
    return load;
  }
}
