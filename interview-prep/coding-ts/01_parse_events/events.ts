// Drill 1: parse claim events. Read the README one stage at a time.
// Every function throws until you write it, so every test fails at first.

export type ClaimEvent =
  | { kind: "submitted"; claimId: string; amountCents: number }
  | { kind: "denied"; claimId: string; reason: string };
// Stage 2 adds "paid" and "appealed" here.

export type Status = ClaimEvent["kind"];

export class EventError extends Error {
  override name = "EventError";
}

export function parseEvent(raw: unknown): ClaimEvent {
  void raw;
  throw new Error("not implemented");
}

export interface BatchResult {
  events: ClaimEvent[];
  errors: { index: number; message: string }[];
}

export function parseBatch(text: string): BatchResult {
  void text;
  throw new Error("not implemented");
}

export function claimStatus(events: readonly ClaimEvent[]): Status {
  void events;
  throw new Error("not implemented");
}

export function describe(event: ClaimEvent): string {
  void event;
  throw new Error("not implemented");
}
