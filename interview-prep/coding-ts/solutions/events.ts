/** Reference answer for drill 1. Read it only after your own version passes. */

export type ClaimEvent =
  | { kind: "submitted"; claimId: string; amountCents: number }
  | { kind: "denied"; claimId: string; reason: string }
  | { kind: "paid"; claimId: string; amountCents: number; paidOn: string }
  | { kind: "appealed"; claimId: string; level: 1 | 2 };

export type Status = ClaimEvent["kind"];

export class EventError extends Error {
  override name = "EventError";
}

type Fields = Record<string, unknown>;

function str(obj: Fields, key: string): string {
  const value = obj[key];
  if (typeof value !== "string" || value === "") throw new EventError(`${key} must be a non-empty string`);
  return value;
}

function cents(obj: Fields, key: string): number {
  const value = obj[key];
  if (typeof value !== "number" || !Number.isInteger(value) || value < 0) {
    throw new EventError(`${key} must be a whole number of cents, 0 or more`);
  }
  return value;
}

function isoDate(obj: Fields, key: string): string {
  const value = str(obj, key);
  const match = /^(\d{4})-(\d{2})-(\d{2})$/.exec(value);
  // Round-trip through Date to reject impossible dates such as 2027-02-30.
  if (!match || new Date(`${value}T00:00:00Z`).toISOString().slice(0, 10) !== value) {
    throw new EventError(`${key} must be a real date as YYYY-MM-DD`);
  }
  return value;
}

/** Stages 1 and 2: turn one untrusted value into a ClaimEvent, or throw EventError. */
export function parseEvent(raw: unknown): ClaimEvent {
  if (typeof raw !== "object" || raw === null || Array.isArray(raw)) {
    throw new EventError("event must be an object");
  }
  const obj = raw as Fields;
  const claimId = str(obj, "claimId");
  switch (obj["kind"]) {
    case "submitted":
      return { kind: "submitted", claimId, amountCents: cents(obj, "amountCents") };
    case "denied":
      return { kind: "denied", claimId, reason: str(obj, "reason") };
    case "paid":
      return { kind: "paid", claimId, amountCents: cents(obj, "amountCents"), paidOn: isoDate(obj, "paidOn") };
    case "appealed": {
      const level = obj["level"];
      if (level !== 1 && level !== 2) throw new EventError("level must be 1 or 2");
      return { kind: "appealed", claimId, level };
    }
    default:
      throw new EventError(`unknown kind: ${JSON.stringify(obj["kind"])}`);
  }
}

export interface BatchResult {
  events: ClaimEvent[];
  errors: { index: number; message: string }[];
}

/** Stage 3: parse a JSON array, keeping the good events and reporting each bad one by index. */
export function parseBatch(text: string): BatchResult {
  let rows: unknown;
  try {
    rows = JSON.parse(text);
  } catch {
    return { events: [], errors: [{ index: -1, message: "not valid JSON" }] };
  }
  if (!Array.isArray(rows)) return { events: [], errors: [{ index: -1, message: "expected a JSON array" }] };
  const result: BatchResult = { events: [], errors: [] };
  rows.forEach((row, index) => {
    try {
      result.events.push(parseEvent(row));
    } catch (error) {
      if (!(error instanceof EventError)) throw error;
      result.errors.push({ index, message: error.message });
    }
  });
  return result;
}

const NEXT: Record<Status, readonly Status[]> = {
  submitted: ["denied", "paid"],
  denied: ["appealed"],
  appealed: ["paid", "denied"],
  paid: [],
};

/** Stage 4: the claim's current status after its events, in order. Rejects illegal moves. */
export function claimStatus(events: readonly ClaimEvent[]): Status {
  const [first, ...rest] = events;
  if (!first) throw new EventError("no events");
  if (first.kind !== "submitted") throw new EventError(`a claim starts with submitted, not ${first.kind}`);
  let status: Status = "submitted";
  for (const event of rest) {
    if (event.claimId !== first.claimId) throw new EventError("events are for more than one claim");
    if (!NEXT[status].includes(event.kind)) throw new EventError(`can't go from ${status} to ${event.kind}`);
    status = event.kind;
  }
  return status;
}

/** Stage 4: one line for a person. The `never` check makes a new event kind a compile error here. */
export function describe(event: ClaimEvent): string {
  switch (event.kind) {
    case "submitted":
      return `Claim ${event.claimId} submitted for $${(event.amountCents / 100).toFixed(2)}`;
    case "denied":
      return `Claim ${event.claimId} denied: ${event.reason}`;
    case "paid":
      return `Claim ${event.claimId} paid $${(event.amountCents / 100).toFixed(2)} on ${event.paidOn}`;
    case "appealed":
      return `Claim ${event.claimId} appealed (level ${event.level})`;
    default: {
      const unreachable: never = event;
      return unreachable;
    }
  }
}
