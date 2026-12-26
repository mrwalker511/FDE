/**
 * The eval gate: score a target on a dataset and exit 1 below the threshold.
 *
 *   node src/evals/cli.ts --dataset examples/denials/cases.jsonl \
 *     --target examples/denials/target.ts:keywordClassify \
 *     --scorer exact_match --threshold 0.8 --report eval-report.md
 *
 * Use --replay <trace.jsonl> instead of --target to rescore saved outputs without a model.
 *
 * Exit codes: 0 pass, 1 below threshold, 2 bad arguments or data.
 */
import { writeFile } from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { parseArgs } from "node:util";
import { loadCases } from "./dataset.ts";
import { buildReport, meets, passRate, replayTarget, runEval, toMarkdown, type Target } from "./runner.ts";
import { getScorer } from "./scorers.ts";

/** Load `path/to/file.ts:exportName`. */
export async function loadTarget(spec: string): Promise<Target> {
  const cut = spec.lastIndexOf(":");
  if (cut <= 0 || cut === spec.length - 1) {
    throw new Error(`target must look like file.ts:exportName, got "${spec}"`);
  }
  const file = path.resolve(spec.slice(0, cut));
  const exportName = spec.slice(cut + 1);
  const mod = (await import(pathToFileURL(file).href)) as Record<string, unknown>;
  const target = mod[exportName];
  if (typeof target !== "function") throw new Error(`"${exportName}" in ${file} is not a function`);
  return target as Target;
}

export async function main(argv: string[]): Promise<number> {
  let values;
  try {
    ({ values } = parseArgs({
      args: argv,
      options: {
        dataset: { type: "string" },
        target: { type: "string" },
        replay: { type: "string" },
        scorer: { type: "string", multiple: true },
        threshold: { type: "string" },
        split: { type: "string" },
        name: { type: "string" },
        "trace-dir": { type: "string", default: "traces" },
        "no-trace": { type: "boolean", default: false },
        report: { type: "string" },
        concurrency: { type: "string", default: "4" },
      },
    }));
  } catch (error) {
    console.error(`error: ${(error as Error).message}`);
    return 2;
  }
  if (!values.dataset || !(values.target || values.replay) || !values.scorer?.length) {
    console.error("error: --dataset, --target (or --replay) and at least one --scorer are required");
    return 2;
  }
  const threshold = values.threshold === undefined ? undefined : Number(values.threshold);
  if (threshold !== undefined && !(threshold >= 0 && threshold <= 1)) {
    console.error("error: --threshold must be between 0 and 1");
    return 2;
  }
  let cases, target, scorers;
  try {
    cases = await loadCases(values.dataset, values.split === undefined ? {} : { split: values.split });
    target = values.replay ? await replayTarget(values.replay, cases) : await loadTarget(values.target ?? "");
    scorers = values.scorer.map(getScorer);
  } catch (error) {
    console.error(`error: ${(error as Error).message}`);
    return 2;
  }
  if (cases.length === 0) {
    console.error("error: no cases to run");
    return 2;
  }
  const name = values.name ?? path.basename(values.dataset, path.extname(values.dataset));
  const results = await runEval(cases, target, scorers, {
    concurrency: Number(values.concurrency),
    runName: name,
    ...(values["no-trace"] ? {} : { traceDir: values["trace-dir"] }),
  });
  const report = buildReport(results, name);
  const markdown = toMarkdown(report, threshold === undefined ? {} : { threshold });
  console.log(markdown);
  if (values.report) await writeFile(values.report, markdown + "\n", "utf8");
  if (threshold !== undefined && !meets(report, threshold)) {
    console.error(`Eval gate failed: ${(passRate(report) * 100).toFixed(1)}% is below ${threshold * 100}%`);
    return 1;
  }
  return 0;
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? "").href) {
  process.exitCode = await main(process.argv.slice(2));
}
