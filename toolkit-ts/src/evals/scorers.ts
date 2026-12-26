/**
 * Binary pass/fail scorers, the TypeScript twin of fdekit.evals.scorers.
 *
 * Keep scorers binary: a pass or fail per failure mode is easier to trust, explain to a
 * customer and gate on than a 1-to-10 scale. Write code checks first, and add an LLM judge
 * only for what code can't check.
 */
import type { Case } from "./dataset.ts";
import type { LLMClient } from "../llm.ts";

export interface Score {
  readonly name: string;
  readonly passed: boolean;
  readonly detail: string;
}

/** A scorer may be async, because an LLM judge has to await the model. */
export type Scorer = ((testCase: Case, output: unknown) => Score | Promise<Score>) & {
  readonly scorerName?: string;
};

const asText = (value: unknown): string =>
  typeof value === "string" ? value : JSON.stringify(value ?? null);

const normalize = (value: unknown): string => asText(value).trim().toLowerCase().split(/\s+/).join(" ");

function parseJson(value: unknown): unknown {
  if (typeof value === "object" && value !== null) return value;
  let text = asText(value).trim();
  // Tolerate a fenced ```json block, which models often return.
  const fenced = /```(?:json)?\s*([\s\S]*?)```/.exec(text);
  if (fenced?.[1] !== undefined) text = fenced[1].trim();
  return JSON.parse(text);
}

function named(name: string, fn: (c: Case, o: unknown) => Score | Promise<Score>): Scorer {
  return Object.assign(fn, { scorerName: name });
}

export const exactMatch: Scorer = named("exact_match", (c, output) => {
  const passed = normalize(output) === normalize(c.expected);
  const detail = passed ? "" : `expected ${asText(c.expected)}, got ${asText(output).slice(0, 80)}`;
  return { name: "exact_match", passed, detail };
});

export const contains: Scorer = named("contains", (c, output) => {
  const passed = normalize(output).includes(normalize(c.expected));
  return { name: "contains", passed, detail: passed ? "" : `missing ${asText(c.expected)}` };
});

export const jsonValid: Scorer = named("json_valid", (_c, output) => {
  try {
    parseJson(output);
    return { name: "json_valid", passed: true, detail: "" };
  } catch (error) {
    return { name: "json_valid", passed: false, detail: `not JSON: ${(error as Error).message}` };
  }
});

/** Output is JSON and output[field] equals the expected value for that field. */
export function fieldMatch(field: string): Scorer {
  const name = `field_match:${field}`;
  return named(name, (c, output) => {
    let parsed: unknown;
    try {
      parsed = parseJson(output);
    } catch {
      return { name, passed: false, detail: "output is not JSON" };
    }
    if (typeof parsed !== "object" || parsed === null || !(field in parsed)) {
      return { name, passed: false, detail: `output has no "${field}" field` };
    }
    const got = (parsed as Record<string, unknown>)[field];
    const want =
      typeof c.expected === "object" && c.expected !== null
        ? (c.expected as Record<string, unknown>)[field]
        : c.expected;
    const passed = normalize(got) === normalize(want);
    return { name, passed, detail: passed ? "" : `expected ${asText(want)}, got ${asText(got)}` };
  });
}

export function regex(pattern: string): Scorer {
  const compiled = new RegExp(pattern, "is");
  const name = `regex:${pattern}`;
  return named(name, (_c, output) => {
    const passed = compiled.test(asText(output));
    return { name, passed, detail: passed ? "" : "no match" };
  });
}

const JUDGE_PROMPT = (criterion: string, input: string, expected: string, output: string) =>
  `You are grading one output from an AI system against one criterion.

Criterion: ${criterion}

Input given to the system:
<input>
${input}
</input>

Reference answer (may be empty):
<reference>
${expected}
</reference>

System output:
<output>
${output}
</output>

Reply with PASS or FAIL on the first line, then one sentence explaining why.`;

/**
 * An LLM-as-judge scorer for one binary criterion. Check the judge against your own labels
 * with `judgeAlignment` before trusting it.
 */
export function llmJudge(client: LLMClient, criterion: string, name = "llm_judge"): Scorer {
  return named(name, async (c, output) => {
    const prompt = JUDGE_PROMPT(
      criterion,
      asText(c.input),
      c.expected === undefined ? "" : asText(c.expected),
      asText(output),
    );
    const reply = (await client.complete(prompt)).text.trim();
    const [first = "", ...rest] = reply.split("\n");
    const verdict = first.trim().toUpperCase();
    const why = rest.join("\n").trim();
    if (verdict.startsWith("PASS")) return { name, passed: true, detail: why };
    if (verdict.startsWith("FAIL")) return { name, passed: false, detail: why };
    return { name, passed: false, detail: `unparseable judge reply: ${reply.slice(0, 80)}` };
  });
}

export interface JudgeAlignment {
  /** Share of human-labeled failures the judge also failed. Null when there are none. */
  readonly tpr: number | null;
  /** Share of human-labeled passes the judge also passed. Null when there are none. */
  readonly tnr: number | null;
  readonly failures: number;
  readonly passes: number;
}

/** Compare a judge's verdicts with human labels, with failure as the positive class. */
export function judgeAlignment(human: readonly boolean[], judge: readonly boolean[]): JudgeAlignment {
  if (human.length !== judge.length) throw new Error("human and judge need one verdict per case");
  const onFailures = judge.filter((_, i) => !human[i]);
  const onPasses = judge.filter((_, i) => human[i]);
  return {
    tpr: onFailures.length ? onFailures.filter((j) => !j).length / onFailures.length : null,
    tnr: onPasses.length ? onPasses.filter((j) => j).length / onPasses.length : null,
    failures: onFailures.length,
    passes: onPasses.length,
  };
}

/** Build a scorer from a CLI spec such as `exact_match` or `field_match:label`. */
export function getScorer(spec: string): Scorer {
  const [name, ...rest] = spec.split(":");
  const arg = rest.join(":");
  const simple: Record<string, Scorer> = { exact_match: exactMatch, contains, json_valid: jsonValid };
  const factories: Record<string, (a: string) => Scorer> = { field_match: fieldMatch, regex };
  if (name !== undefined && simple[name] && !arg) return simple[name];
  if (name !== undefined && factories[name] && arg) return factories[name](arg);
  const known = [...Object.keys(simple), ...Object.keys(factories).map((n) => `${n}:<arg>`)].sort();
  throw new Error(`unknown scorer "${spec}"; choose from ${known.join(", ")}`);
}
