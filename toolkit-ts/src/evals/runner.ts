/**
 * Run a target over a dataset with bounded concurrency, score every output, save a trace,
 * and summarize the run as a results table. The TypeScript twin of fdekit's runner and report.
 */
import { mkdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import type { Case } from "./dataset.ts";
import type { Score, Scorer } from "./scorers.ts";

/** Return this from a target, instead of a bare value, to report cost. */
export interface TargetOutput {
  readonly kind: "target-output";
  readonly output: unknown;
  readonly costUsd: number;
}

export const targetOutput = (output: unknown, costUsd = 0): TargetOutput => ({
  kind: "target-output",
  output,
  costUsd,
});

export type Target = (input: unknown) => unknown | Promise<unknown>;

export interface CaseResult {
  readonly case: Case;
  readonly output: unknown;
  readonly scores: readonly Score[];
  readonly latencyMs: number;
  readonly costUsd: number;
  readonly error: string | null;
  /** A case passes only when the target ran and every scorer passed. */
  readonly passed: boolean;
}

const isTargetOutput = (value: unknown): value is TargetOutput =>
  typeof value === "object" && value !== null && (value as { kind?: unknown }).kind === "target-output";

async function runOne(c: Case, target: Target, scorers: readonly Scorer[]): Promise<CaseResult> {
  const start = performance.now();
  let raw: unknown;
  try {
    raw = await target(c.input);
  } catch (error) {
    // A crashing case is a failed case, not a crashed run.
    const latencyMs = performance.now() - start;
    const message = error instanceof Error ? `${error.name}: ${error.message}` : String(error);
    return { case: c, output: null, scores: [], latencyMs, costUsd: 0, error: message, passed: false };
  }
  const latencyMs = performance.now() - start;
  const [output, costUsd] = isTargetOutput(raw) ? [raw.output, raw.costUsd] : [raw, 0];
  const scores: Score[] = [];
  for (const scorer of scorers) {
    try {
      scores.push(await scorer(c, output));
    } catch (error) {
      const name = scorer.scorerName ?? "scorer";
      scores.push({ name, passed: false, detail: `scorer error: ${(error as Error).message}` });
    }
  }
  return { case: c, output, scores, latencyMs, costUsd, error: null, passed: scores.every((s) => s.passed) };
}

/** Map with at most `limit` promises in flight, keeping results in input order. */
export async function mapLimit<T, R>(items: readonly T[], limit: number, fn: (item: T) => Promise<R>): Promise<R[]> {
  const results = new Array<R>(items.length);
  let next = 0;
  const worker = async () => {
    while (next < items.length) {
      const index = next++;
      results[index] = await fn(items[index] as T);
    }
  };
  await Promise.all(Array.from({ length: Math.max(1, Math.min(limit, items.length)) }, worker));
  return results;
}

export interface RunOptions {
  concurrency?: number;
  traceDir?: string;
  runName?: string;
}

export async function runEval(
  cases: readonly Case[],
  target: Target,
  scorers: readonly Scorer[],
  options: RunOptions = {},
): Promise<CaseResult[]> {
  if (scorers.length === 0) throw new Error("runEval needs at least one scorer");
  const results = await mapLimit(cases, options.concurrency ?? 4, (c) => runOne(c, target, scorers));
  if (options.traceDir !== undefined) await writeTrace(results, options.traceDir, options.runName ?? "eval");
  return results;
}

/** Write one JSON line per case to `<traceDir>/<timestamp>-<runName>.jsonl`. */
export async function writeTrace(results: readonly CaseResult[], traceDir: string, runName: string): Promise<string> {
  await mkdir(traceDir, { recursive: true });
  const stamp = new Date().toISOString().replace(/[-:]/g, "").replace(/\.\d+Z$/, "Z");
  const file = path.join(traceDir, `${stamp}-${runName}.jsonl`);
  const lines = results.map((r) =>
    JSON.stringify({
      case_id: r.case.id,
      tags: r.case.tags,
      split: r.case.split,
      input: r.case.input,
      expected: r.case.expected,
      output: r.output,
      passed: r.passed,
      scores: r.scores,
      latency_ms: Math.round(r.latencyMs * 100) / 100,
      cost_usd: r.costUsd,
      error: r.error,
    }),
  );
  await writeFile(file, lines.join("\n") + "\n", "utf8");
  return file;
}

/**
 * A target that replays saved outputs from a trace file (this toolkit's or the Python one's)
 * instead of calling a model. Use it to rescore old outputs with new scorers at no cost, or
 * to check that two eval harnesses agree on the same outputs. Look-ups are by case id, so
 * build the target with the cases, and it throws for a case the trace doesn't have.
 */
export async function replayTarget(traceFile: string, cases: readonly Case[]): Promise<Target> {
  const byId = new Map<string, unknown>();
  for (const line of (await readFile(traceFile, "utf8")).split(/\r?\n/)) {
    if (!line.trim()) continue;
    const row = JSON.parse(line) as { case_id?: unknown; output?: unknown };
    byId.set(String(row.case_id), row.output);
  }
  const idByInput = new Map(cases.map((c) => [JSON.stringify(c.input), c.id]));
  return (input: unknown) => {
    const id = idByInput.get(JSON.stringify(input));
    if (id === undefined || !byId.has(id)) throw new Error(`no saved output for this case in ${traceFile}`);
    return byId.get(id);
  };
}

export interface SliceStat {
  readonly name: string;
  readonly passed: number;
  readonly total: number;
}

export interface EvalReport {
  readonly name: string;
  readonly total: number;
  readonly passed: number;
  readonly errors: number;
  readonly costUsd: number;
  readonly p50LatencyMs: number;
  readonly byScorer: readonly SliceStat[];
  readonly byTag: readonly SliceStat[];
  readonly failures: readonly CaseResult[];
}

export const passRate = (r: EvalReport): number => (r.total ? r.passed / r.total : 0);
export const meets = (r: EvalReport, threshold: number): boolean => r.total > 0 && passRate(r) >= threshold;

function median(values: readonly number[]): number {
  if (values.length === 0) return 0;
  const sorted = [...values].sort((a, b) => a - b);
  const mid = Math.floor(sorted.length / 2);
  return sorted.length % 2 ? (sorted[mid] as number) : ((sorted[mid - 1] as number) + (sorted[mid] as number)) / 2;
}

function tally(entries: Iterable<[string, boolean]>): SliceStat[] {
  const counts = new Map<string, { passed: number; total: number }>();
  for (const [name, passed] of entries) {
    const entry = counts.get(name) ?? { passed: 0, total: 0 };
    entry.passed += Number(passed);
    entry.total += 1;
    counts.set(name, entry);
  }
  return [...counts.entries()].sort(([a], [b]) => a.localeCompare(b)).map(([name, v]) => ({ name, ...v }));
}

export function buildReport(results: readonly CaseResult[], name = "eval"): EvalReport {
  return {
    name,
    total: results.length,
    passed: results.filter((r) => r.passed).length,
    errors: results.filter((r) => r.error !== null).length,
    costUsd: results.reduce((sum, r) => sum + r.costUsd, 0),
    p50LatencyMs: median(results.map((r) => r.latencyMs)),
    byScorer: tally(results.flatMap((r) => r.scores.map((s): [string, boolean] => [s.name, s.passed]))),
    byTag: tally(results.flatMap((r) => r.case.tags.map((t): [string, boolean] => [t, r.passed]))),
    failures: results.filter((r) => !r.passed),
  };
}

const pct = (x: number, digits = 1) => `${(x * 100).toFixed(digits)}%`;

export function toMarkdown(report: EvalReport, options: { threshold?: number; maxFailures?: number } = {}): string {
  const { threshold, maxFailures = 10 } = options;
  let verdict = "";
  if (threshold !== undefined) {
    verdict = `${meets(report, threshold) ? " (PASS)" : " (FAIL)"}, threshold ${pct(threshold, 0)}`;
  }
  const lines = [
    `## Eval: ${report.name}`,
    "",
    "| Metric | Value |",
    "|---|---|",
    `| Pass rate | ${pct(passRate(report))} (${report.passed}/${report.total})${verdict} |`,
    `| Errors | ${report.errors} |`,
    `| Cost | $${report.costUsd.toFixed(4)} |`,
    `| p50 latency | ${report.p50LatencyMs.toFixed(0)} ms |`,
    "",
  ];
  for (const [title, stats] of [["Scorer", report.byScorer], ["Tag", report.byTag]] as const) {
    if (stats.length === 0) continue;
    lines.push(`| ${title} | Pass rate | Passed |`, "|---|---|---|");
    for (const s of stats) lines.push(`| ${s.name} | ${pct(s.total ? s.passed / s.total : 0)} | ${s.passed}/${s.total} |`);
    lines.push("");
  }
  if (report.failures.length) {
    lines.push("### Failures", "", "| Case | Why |", "|---|---|");
    for (const r of report.failures.slice(0, maxFailures)) {
      const why = r.error ?? r.scores.filter((s) => !s.passed).map((s) => `${s.name}: ${s.detail}`).join("; ");
      lines.push(`| ${r.case.id} | ${why.replaceAll("|", "/")} |`);
    }
    if (report.failures.length > maxFailures) {
      lines.push(`| ... | ${report.failures.length - maxFailures} more in the trace |`);
    }
    lines.push("");
  }
  return lines.join("\n");
}
