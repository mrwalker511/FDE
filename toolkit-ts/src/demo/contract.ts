/**
 * The API contract between the demo's server and its browser front end, written once.
 *
 * Both sides import these schemas, so a change to the shape is a compile error in the code
 * that hasn't caught up, and both sides validate at runtime, because types vanish once the
 * code runs and the other side can always send something unexpected.
 */
import * as z from "zod";

export const LABELS = [
  "missing_documentation",
  "not_medically_necessary",
  "wrong_code",
  "out_of_network",
  "eligibility",
  "other",
] as const;

export const ClassifyRequest = z.object({
  letter: z.string().trim().min(20, "Paste the whole letter (at least 20 characters).").max(20_000),
});
export type ClassifyRequest = z.infer<typeof ClassifyRequest>;

export const ClassifyResponse = z.object({
  label: z.enum(LABELS),
  /** The sentence the label rests on, so a billing specialist can check it in seconds. */
  quote: z.string(),
  source: z.enum(["keyword", "claude"]),
});
export type ClassifyResponse = z.infer<typeof ClassifyResponse>;

export const ErrorResponse = z.object({ error: z.string() });

/** Plain-English names for the screen. `satisfies` checks every label has one. */
export const LABEL_TEXT = {
  missing_documentation: "Missing documentation",
  not_medically_necessary: "Not medically necessary",
  wrong_code: "Coding problem",
  out_of_network: "Out of network",
  eligibility: "Eligibility",
  other: "Other, needs a person",
} satisfies Record<(typeof LABELS)[number], string>;
