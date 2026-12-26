import { mkdtemp, readFile, readdir } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import { describe, expect, it, vi } from "vitest";
import { DatasetError, loadCases, parseCases } from "../src/evals/dataset.ts";
import { main } from "../src/evals/cli.ts";
import { buildReport, mapLimit, meets, runEval, targetOutput, toMarkdown } from "../src/evals/runner.ts";
import { contains, exactMatch, fieldMatch, getScorer, jsonValid, judgeAlignment, llmJudge, regex } from "../src/evals/scorers.ts";
import { FakeClient } from "../src/llm.ts";

const one = (expected: unknown, extra: Record<string, unknown> = {}) =>
  parseCases(JSON.stringify({ id: "c1", input: "in", expected, ...extra }))[0]!;

describe("parseCases", () => {
  it("applies defaults and skips comments", () => {
    const cases = parseCases('// note\n{"id": 7, "input": "x"}\n\n');
    expect(cases).toEqual([{ id: "7", input: "x", tags: [], split: "dev", metadata: {} }]);
  });
  it("reports the line of bad JSON, a missing input and a duplicate id", () => {
    expect(() => parseCases("{bad", "f.jsonl")).toThrow(/f.jsonl:1: invalid JSON/);
    expect(() => parseCases('{"id": "a"}')).toThrow(DatasetError);
    expect(() => parseCases('{"id":"a","input":1}\n{"id":"a","input":2}')).toThrow(/:2: duplicate/);
  });
  it("loads the denial dataset and filters by split", async () => {
    const all = await loadCases("examples/denials/cases.jsonl");
    const test = await loadCases("examples/denials/cases.jsonl", { split: "test" });
    expect(all).toHaveLength(16);
    expect(test.length).toBeGreaterThan(0);
    expect(test.every((c) => c.split === "test")).toBe(true);
  });
});

describe("scorers", () => {
  it("exactMatch ignores case and spacing", () => {
    expect(exactMatch(one("Wrong_Code"), "  wrong_code ")).toMatchObject({ passed: true });
    expect(exactMatch(one("a"), "b")).toMatchObject({ passed: false });
  });
  it("contains, jsonValid, regex and fieldMatch", () => {
    expect(contains(one("denied"), "Claim DENIED today")).toMatchObject({ passed: true });
    expect(jsonValid(one(null), '```json\n{"a": 1}\n```')).toMatchObject({ passed: true });
    expect(jsonValid(one(null), "nope")).toMatchObject({ passed: false });
    expect(regex("cpt \\d{5}")(one(null), "CPT 27447")).toMatchObject({ passed: true });
    const label = fieldMatch("label");
    expect(label(one({ label: "eligibility" }), '{"label": "Eligibility"}')).toMatchObject({ passed: true });
    expect(label(one("x"), '{"other": 1}')).toMatchObject({ passed: false });
    expect(label(one("x"), "not json")).toMatchObject({ passed: false });
  });
  it("getScorer parses specs and rejects unknown ones", () => {
    expect(getScorer("field_match:label").scorerName).toBe("field_match:label");
    expect(() => getScorer("nope")).toThrow(/choose from/);
  });
  it("llmJudge parses PASS, FAIL and garbage", async () => {
    const judge = llmJudge(new FakeClient({ replies: ["PASS\nquotes the letter", "FAIL\nno quote", "maybe"] }), "quotes");
    expect(await judge(one(null), "out")).toMatchObject({ passed: true, detail: "quotes the letter" });
    expect(await judge(one(null), "out")).toMatchObject({ passed: false });
    expect(await judge(one(null), "out")).toMatchObject({ passed: false, detail: expect.stringContaining("unparseable") });
  });
  it("judgeAlignment reports TPR and TNR with failure as positive", () => {
    expect(judgeAlignment([false, false, true, true], [false, true, true, true])).toEqual({ tpr: 0.5, tnr: 1, failures: 2, passes: 2 });
    expect(judgeAlignment([true], [true]).tpr).toBeNull();
    expect(() => judgeAlignment([true], [])).toThrow();
  });
});

describe("runEval and the report", () => {
  it("keeps order under concurrency and counts errors as failures", async () => {
    const cases = parseCases(['{"id":"a","input":"x","expected":"x","tags":["t1"]}', '{"id":"b","input":"boom","expected":"x"}', '{"id":"c","input":"y","expected":"x","tags":["t1"]}'].join("\n"));
    const target = async (input: unknown) => {
      if (input === "boom") throw new Error("kaput");
      return targetOutput(input, 0.01);
    };
    const results = await runEval(cases, target, [exactMatch], { concurrency: 2 });
    expect(results.map((r) => r.case.id)).toEqual(["a", "b", "c"]);
    expect(results.map((r) => r.passed)).toEqual([true, false, false]);
    expect(results[1]?.error).toBe("Error: kaput");
    const report = buildReport(results, "demo");
    expect(report.costUsd).toBeCloseTo(0.02);
    expect(report.byTag).toEqual([{ name: "t1", passed: 1, total: 2 }]);
    expect(meets(report, 0.3)).toBe(true);
    expect(meets(report, 0.5)).toBe(false);
    const md = toMarkdown(report, { threshold: 0.5 });
    expect(md).toContain("33.3% (1/3) (FAIL), threshold 50%");
    expect(md).toContain("| b | Error: kaput |");
  });
  it("mapLimit never runs more than the limit at once", async () => {
    let live = 0;
    let peak = 0;
    await mapLimit([1, 2, 3, 4, 5, 6], 2, async () => {
      peak = Math.max(peak, ++live);
      await new Promise((r) => setTimeout(r, 5));
      live--;
    });
    expect(peak).toBe(2);
  });
  it("writes a JSONL trace", async () => {
    const dir = await mkdtemp(path.join(tmpdir(), "fdekit-"));
    await runEval(parseCases('{"id":"a","input":"x","expected":"x"}'), (x) => x, [exactMatch], { traceDir: dir, runName: "t" });
    const [file] = await readdir(dir);
    expect(file).toMatch(/-t\.jsonl$/);
    const row = JSON.parse(await readFile(path.join(dir, file!), "utf8"));
    expect(row).toMatchObject({ case_id: "a", passed: true });
  });
});

describe("eval CLI", () => {
  const args = (threshold: string) => [
    "--dataset", "examples/denials/cases.jsonl",
    "--target", "examples/denials/target.ts:keywordClassify",
    "--scorer", "exact_match", "--threshold", threshold, "--no-trace",
  ];
  it("passes the keyword baseline at 80% and fails it at 100%", async () => {
    const log = vi.spyOn(console, "log").mockImplementation(() => {});
    const err = vi.spyOn(console, "error").mockImplementation(() => {});
    expect(await main(args("0.8"))).toBe(0);
    expect(log.mock.calls.flat().join("\n")).toContain("93.8% (15/16) (PASS)");
    expect(await main(args("1"))).toBe(1);
    expect(await main(["--dataset", "x"])).toBe(2);
    expect(await main([...args("0.8").slice(0, -3), "--threshold", "7"])).toBe(2);
    log.mockRestore();
    err.mockRestore();
  });
  it("writes the report file", async () => {
    const dir = await mkdtemp(path.join(tmpdir(), "fdekit-"));
    const out = path.join(dir, "r.md");
    vi.spyOn(console, "log").mockImplementation(() => {});
    expect(await main([...args("0.8"), "--report", out])).toBe(0);
    expect(await readFile(out, "utf8")).toContain("## Eval: cases");
    vi.restoreAllMocks();
  });
});

describe("replay", () => {
  it("rescores a saved trace, including one written by the Python toolkit", async () => {
    const dir = await mkdtemp(path.join(tmpdir(), "fdekit-"));
    const trace = path.join(dir, "py-trace.jsonl");
    // The Python toolkit's trace format: one row per case with case_id and output.
    const { writeFile } = await import("node:fs/promises");
    await writeFile(trace, ['{"case_id": "d-001", "output": "missing_documentation"}', '{"case_id": "d-002", "output": "wrong_code"}', ""].join("\n"));
    const log = vi.spyOn(console, "log").mockImplementation(() => {});
    vi.spyOn(console, "error").mockImplementation(() => {});
    const code = await main(["--dataset", "examples/denials/cases.jsonl", "--replay", trace, "--scorer", "exact_match", "--no-trace"]);
    const out = log.mock.calls.flat().join("\n");
    vi.restoreAllMocks();
    expect(code).toBe(0);
    // d-001 matches, d-002 is wrong, and the other 14 cases have no saved output.
    expect(out).toContain("6.3% (1/16)");
    expect(out).toContain("no saved output");
  });
});
