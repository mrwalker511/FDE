/**
 * Reference answer for drill 4, with each fix marked. Read it after you've written your own
 * list of bugs.
 */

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
  // FIX 2: strip commas as well as "$" (parseFloat("1,234.50") is 1), and round to whole
  // cents so float error (0.1 + 0.2) never reaches the totals.
  const dollars = Number(amount.replace(/[$,\s]/g, ""));
  if (!Number.isFinite(dollars)) throw new Error(`not an amount: ${amount}`);
  return Math.round(dollars * 100);
}

export async function weeklyReport(claimIds: string[], getClaim: (id: string) => Promise<Claim>): Promise<Report> {
  const report: Report = { deniedCount: 0, deniedCents: 0, deniedCentsByPayer: {}, failed: [] };
  // FIX 4: de-duplicate before any await. The original checked `seen` before awaiting but
  // added to it after, so two copies of one id both passed the check while the first loaded.
  const unique = [...new Set(claimIds)];
  // FIX 1: forEach ignores the Promises its callback returns, so the report was returned
  // before any claim loaded. Map to Promises and await them all.
  await Promise.all(
    unique.map(async (id) => {
      let claim: Claim;
      try {
        claim = await getClaim(id);
      } catch {
        // FIX 3: a claim that failed to load is reported, not silently skipped.
        report.failed.push(id);
        return;
      }
      if (claim.status !== "denied") return;
      const cents = toCents(claim.billed);
      report.deniedCount += 1;
      report.deniedCents += cents;
      // Not a bug: ?? 0 starts each payer at zero.
      report.deniedCentsByPayer[claim.payer] = (report.deniedCentsByPayer[claim.payer] ?? 0) + cents;
    }),
  );
  report.failed.sort();
  return report;
}
