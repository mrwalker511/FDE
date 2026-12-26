// Drill 4: the weekly denial report is wrong. Find and fix the bugs. Don't rewrite it.

export interface Claim {
  id: string;
  payer: string;
  /** As the billing system exports it, for example "$1,234.50". */
  billed: string;
  status: "paid" | "denied";
}

export interface Report {
  deniedCount: number;
  deniedCents: number;
  deniedCentsByPayer: Record<string, number>;
  failed: string[];
}

/** "$1,234.50" to 123450. */
export function toCents(amount: string): number {
  const dollars = parseFloat(amount.replace("$", ""));
  if (!Number.isFinite(dollars)) throw new Error(`not an amount: ${amount}`);
  return dollars * 100;
}

export async function weeklyReport(claimIds: string[], getClaim: (id: string) => Promise<Claim>): Promise<Report> {
  const report: Report = { deniedCount: 0, deniedCents: 0, deniedCentsByPayer: {}, failed: [] };
  const seen = new Set<string>();
  claimIds.forEach(async (id) => {
    if (seen.has(id)) return;
    try {
      const claim = await getClaim(id);
      seen.add(id);
      if (claim.status !== "denied") return;
      const cents = toCents(claim.billed);
      report.deniedCount += 1;
      report.deniedCents += cents;
      report.deniedCentsByPayer[claim.payer] = (report.deniedCentsByPayer[claim.payer] ?? 0) + cents;
    } catch {
      return;
    }
  });
  report.failed.sort();
  return report;
}
