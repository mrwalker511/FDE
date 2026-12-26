import { describe, expect, it } from "vitest";
import { load } from "../load.ts";

const { weeklyReport, toCents } = await load<typeof import("../solutions/report.ts")>(import.meta.url, "report.ts");
type Claim = import("../solutions/report.ts").Claim;

const CLAIMS: Record<string, Claim> = {
  c1: { id: "c1", payer: "Payer A", billed: "$1,234.50", status: "denied" },
  c2: { id: "c2", payer: "Payer A", billed: "$0.10", status: "denied" },
  c3: { id: "c3", payer: "Payer B", billed: "$0.20", status: "denied" },
  c4: { id: "c4", payer: "Payer B", billed: "$99.99", status: "paid" },
};
// Each claim takes a different time to load, as a real API does.
const getClaim = async (id: string): Promise<Claim> => {
  await new Promise((r) => setTimeout(r, id.length + Number(id.slice(1)) * 2));
  const claim = CLAIMS[id];
  if (!claim) throw new Error(`404 ${id}`);
  return claim;
};

describe("toCents", () => {
  it("handles dollar signs, commas and float error", () => {
    expect(toCents("$1,234.50")).toBe(123450);
    expect(toCents("$0.29")).toBe(29); // 0.29 * 100 is 28.999999999999996 in floating point
    expect(toCents("17")).toBe(1700);
    expect(() => toCents("n/a")).toThrow();
  });
});

describe("weeklyReport", () => {
  it("waits for every claim before reporting", async () => {
    const report = await weeklyReport(["c1", "c2", "c3", "c4"], getClaim);
    expect(report.deniedCount).toBe(3);
  });
  it("totals denied money in exact cents, overall and by payer", async () => {
    const report = await weeklyReport(["c1", "c2", "c3", "c4"], getClaim);
    expect(report.deniedCents).toBe(123450 + 10 + 20);
    expect(report.deniedCentsByPayer).toEqual({ "Payer A": 123460, "Payer B": 20 });
  });
  it("reports claims that failed to load instead of dropping them", async () => {
    const report = await weeklyReport(["c2", "missing", "c3", "gone"], getClaim);
    expect(report.failed).toEqual(["gone", "missing"]);
    expect(report.deniedCount).toBe(2);
  });
  it("counts a claim listed twice once", async () => {
    const report = await weeklyReport(["c1", "c1", "c2"], getClaim);
    expect(report.deniedCount).toBe(2);
    expect(report.deniedCents).toBe(123460);
  });
});
