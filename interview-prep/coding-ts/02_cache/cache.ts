// Drill 2: a cache that keeps changing. Read the README one stage at a time.

export interface CacheOptions<V> {
  capacity: number;
  ttlMs?: number;
  now?: () => number;
  onEvict?: (key: string, value: V) => void;
}

export class LruCache<V> {
  constructor(options: CacheOptions<V>) {
    void options;
    throw new Error("not implemented");
  }

  get size(): number {
    throw new Error("not implemented");
  }

  get(key: string): V | undefined {
    void key;
    throw new Error("not implemented");
  }

  set(key: string, value: V): void {
    void key;
    void value;
    throw new Error("not implemented");
  }

  delete(key: string): boolean {
    void key;
    throw new Error("not implemented");
  }

  async getOrLoad(key: string, loader: () => Promise<V>): Promise<V> {
    void key;
    void loader;
    throw new Error("not implemented");
  }
}
