/**
 * JSONL datasets of eval cases, validated at the boundary with zod.
 *
 * One case per line:
 *
 *   {"id": "d-001", "input": "...", "expected": "wrong_code", "tags": ["cardiology"], "split": "dev"}
 *
 * Data from a file is `unknown` until a schema says otherwise. Parsing with a schema, rather
 * than casting with `as Case`, is what turns a bad row into a clear error with a line number
 * instead of a crash three functions later.
 */
import { readFile } from "node:fs/promises";
import * as z from "zod";

export const CaseSchema = z.object({
  id: z.coerce.string(),
  input: z.unknown(),
  expected: z.unknown().optional(),
  tags: z.array(z.coerce.string()).default([]),
  split: z.string().default("dev"),
  metadata: z.record(z.string(), z.unknown()).default({}),
});

/** One eval case. The type is derived from the schema, so the two can't drift apart. */
export type Case = z.infer<typeof CaseSchema>;

export class DatasetError extends Error {
  override name = "DatasetError";
}

/** Parse JSONL text. Blank lines and lines starting with `//` are skipped. */
export function parseCases(text: string, source = "<dataset>"): Case[] {
  const cases: Case[] = [];
  const seen = new Set<string>();
  text.split(/\r?\n/).forEach((raw, index) => {
    const line = raw.trim();
    const where = `${source}:${index + 1}`;
    if (!line || line.startsWith("//")) return;
    let row: unknown;
    try {
      row = JSON.parse(line);
    } catch (error) {
      throw new DatasetError(`${where}: invalid JSON (${(error as Error).message})`);
    }
    const parsed = CaseSchema.safeParse(row);
    if (!parsed.success || !("input" in (row as object))) {
      throw new DatasetError(`${where}: each case needs an "id" and an "input"`);
    }
    if (seen.has(parsed.data.id)) {
      throw new DatasetError(`${where}: duplicate case id "${parsed.data.id}"`);
    }
    seen.add(parsed.data.id);
    cases.push(parsed.data);
  });
  return cases;
}

/** Load cases from a JSONL file, optionally keeping only one split (for example "test"). */
export async function loadCases(path: string, options: { split?: string } = {}): Promise<Case[]> {
  const cases = parseCases(await readFile(path, "utf8"), path);
  return options.split === undefined ? cases : cases.filter((c) => c.split === options.split);
}
