import { describe as group, expect, it } from "vitest";
import { load } from "../load.ts";

const m = await load<typeof import("../solutions/events.ts")>(import.meta.url, "events.ts");
const { parseEvent, parseBatch, claimStatus, describe, EventError } = m;

group("stage1", () => {
  it("parses submitted and denied events", () => {
    expect(parseEvent({ kind: "submitted", claimId: "c1", amountCents: 12500 })).toEqual({
      kind: "submitted", claimId: "c1", amountCents: 12500,
    });
    expect(parseEvent({ kind: "denied", claimId: "c1", reason: "CO-16" })).toEqual({
      kind: "denied", claimId: "c1", reason: "CO-16",
    });
  });
  it("drops fields it doesn't know", () => {
    expect(parseEvent({ kind: "denied", claimId: "c1", reason: "r", extra: 1 })).not.toHaveProperty("extra");
  });
  it.each([
    [null, /object/],
    [[1], /object/],
    ["submitted", /object/],
    [{ kind: "submitted", amountCents: 1 }, /claimId/],
    [{ kind: "submitted", claimId: "", amountCents: 1 }, /claimId/],
    [{ kind: "submitted", claimId: "c1", amountCents: 12.5 }, /amountCents/],
    [{ kind: "submitted", claimId: "c1", amountCents: -1 }, /amountCents/],
    [{ kind: "denied", claimId: "c1" }, /reason/],
    [{ kind: "voided", claimId: "c1" }, /unknown kind/],
  ])("rejects %j", (raw, message) => {
    expect(() => parseEvent(raw)).toThrow(EventError);
    expect(() => parseEvent(raw)).toThrow(message);
  });
});

group("stage2", () => {
  it("parses paid and appealed events", () => {
    expect(parseEvent({ kind: "paid", claimId: "c1", amountCents: 9000, paidOn: "2027-01-15" })).toEqual({
      kind: "paid", claimId: "c1", amountCents: 9000, paidOn: "2027-01-15",
    });
    expect(parseEvent({ kind: "appealed", claimId: "c1", level: 2 })).toEqual({ kind: "appealed", claimId: "c1", level: 2 });
  });
  it.each([
    [{ kind: "paid", claimId: "c1", amountCents: 1, paidOn: "2027-02-30" }, /paidOn/],
    [{ kind: "paid", claimId: "c1", amountCents: 1, paidOn: "01/15/2027" }, /paidOn/],
    [{ kind: "paid", claimId: "c1", paidOn: "2027-01-15" }, /amountCents/],
    [{ kind: "appealed", claimId: "c1", level: 3 }, /level/],
    [{ kind: "appealed", claimId: "c1", level: "1" }, /level/],
  ])("rejects %j", (raw, message) => {
    expect(() => parseEvent(raw)).toThrow(message);
  });
});

group("stage3", () => {
  it("keeps good events and reports bad ones by index", () => {
    const text = JSON.stringify([
      { kind: "submitted", claimId: "c1", amountCents: 100 },
      { kind: "nope", claimId: "c1" },
      { kind: "denied", claimId: "c1", reason: "CO-50" },
      42,
    ]);
    const result = parseBatch(text);
    expect(result.events.map((e) => e.kind)).toEqual(["submitted", "denied"]);
    expect(result.errors.map((e) => e.index)).toEqual([1, 3]);
    expect(result.errors[0]?.message).toMatch(/unknown kind/);
  });
  it("reports bad JSON and a non-array as one error at index -1", () => {
    expect(parseBatch("[{")).toEqual({ events: [], errors: [{ index: -1, message: expect.stringMatching(/JSON/) }] });
    expect(parseBatch('{"kind": "submitted"}').errors[0]?.index).toBe(-1);
  });
});

group("stage4", () => {
  const sub = { kind: "submitted", claimId: "c1", amountCents: 100 } as const;
  const den = { kind: "denied", claimId: "c1", reason: "CO-16" } as const;
  const app = { kind: "appealed", claimId: "c1", level: 1 } as const;
  const paid = { kind: "paid", claimId: "c1", amountCents: 100, paidOn: "2027-03-01" } as const;

  it("follows legal moves", () => {
    expect(claimStatus([sub])).toBe("submitted");
    expect(claimStatus([sub, den, app, paid])).toBe("paid");
    expect(claimStatus([sub, den, app, den])).toBe("denied");
  });
  it.each([
    [[], /no events/],
    [[den], /starts with submitted/],
    [[sub, app], /submitted to appealed/],
    [[sub, paid, den], /paid to denied/],
    [[sub, { ...den, claimId: "c2" }], /more than one claim/],
  ])("rejects %#", (events, message) => {
    expect(() => claimStatus(events as never)).toThrow(message);
  });
  it("describes each event for a person", () => {
    expect(describe(sub)).toBe("Claim c1 submitted for $1.00");
    expect(describe(den)).toBe("Claim c1 denied: CO-16");
    expect(describe(paid)).toBe("Claim c1 paid $1.00 on 2027-03-01");
    expect(describe(app)).toBe("Claim c1 appealed (level 1)");
  });
});
