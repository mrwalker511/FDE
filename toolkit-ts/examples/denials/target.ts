/**
 * Two targets for the denial-letter example: a keyword baseline and a Claude classifier.
 * The same logic as toolkit/examples/denials/target.py, so the two eval gates agree.
 *
 * The keyword baseline needs no API key. Swap in `claudeClassify` once you have credentials
 * (`ant auth login`, or set ANTHROPIC_API_KEY):
 *
 *   node src/evals/cli.ts --dataset examples/denials/cases.jsonl \
 *     --target examples/denials/target.ts:claudeClassify --scorer exact_match
 */
import * as z from "zod";
import { ClaudeClient, type LLMClient } from "../../src/llm.ts";
import { targetOutput, type TargetOutput } from "../../src/evals/runner.ts";

import { LABELS } from "../../src/demo/contract.ts";

export { LABELS };

/** A union type built from the array, so a typo in a label is a compile error. */
export type DenialLabel = (typeof LABELS)[number];

// Checked in order; the first label with a matching phrase wins.
const KEYWORDS: ReadonlyArray<readonly [DenialLabel, readonly string[]]> = [
  ["not_medically_necessary", ["medically necessary", "medical policy criteria"]],
  ["out_of_network", ["out of network", "out-of-network", "non-participating"]],
  ["eligibility", ["eligibility", "not an active member", "terminated"]],
  ["wrong_code", ["code", "modifier"]],
  ["missing_documentation", ["documentation", "records", "notes", "not attached"]],
];

export function keywordClassify(letter: unknown): DenialLabel {
  const text = String(letter).toLowerCase();
  for (const [label, phrases] of KEYWORDS) {
    if (phrases.some((p) => text.includes(p))) return label;
  }
  return "other";
}

const SYSTEM =
  "You sort payer denial letters for a clinic's billing team. Reply with JSON only: " +
  `{"label": one of ${LABELS.join(", ")}, "quote": the sentence that gives the reason}.`;

/** What we accept back from the model. Anything else fails the case, visibly, in the trace. */
export const ClassificationSchema = z.object({ label: z.enum(LABELS), quote: z.string() });

/** Build both Claude targets around one client. Tests pass a FakeClient. */
export function makeClaudeTargets(client: LLMClient) {
  async function ask(letter: string) {
    const response = await client.complete(`<letter>\n${letter}\n</letter>`, { system: SYSTEM });
    let parsed: z.infer<typeof ClassificationSchema> | undefined;
    try {
      const result = ClassificationSchema.safeParse(JSON.parse(response.text));
      if (result.success) parsed = result.data;
    } catch {
      // Not JSON: leave parsed undefined.
    }
    return { response, parsed };
  }
  return {
    /** Eval target: the label, or the raw text so exact_match fails it and the trace keeps it. */
    async classify(letter: unknown): Promise<TargetOutput> {
      const { response, parsed } = await ask(String(letter));
      return targetOutput(parsed?.label ?? response.text, response.costUsd);
    },
    /** Demo target: the label and its quote. Throws when the reply breaks the contract. */
    async classifyWithQuote(letter: string) {
      const { parsed } = await ask(letter);
      if (!parsed) throw new Error("model reply did not match the classification schema");
      return { ...parsed, source: "claude" as const };
    },
  };
}

let targets: ReturnType<typeof makeClaudeTargets> | undefined;
const real = () => (targets ??= makeClaudeTargets(new ClaudeClient({ effort: "low", maxTokens: 1024 })));

export const claudeClassify = (letter: unknown) => real().classify(letter);
export const claudeClassifyWithQuote = (letter: string) => real().classifyWithQuote(letter);
