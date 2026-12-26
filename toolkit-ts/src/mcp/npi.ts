/**
 * NPI check-digit validation (the Luhn formula with the 80840 prefix, per CMS).
 * Pure functions with no network, so they are easy to test and safe to expose as a tool.
 * Same logic as toolkit/src/fdekit/mcp_server/npi.py.
 */

function luhnSum(digits: string): number {
  let total = 0;
  [...digits].reverse().forEach((ch, i) => {
    let d = Number(ch);
    if (i % 2 === 0) {
      // Double every second digit, starting from the rightmost payload digit.
      d *= 2;
      if (d > 9) d -= 9;
    }
    total += d;
  });
  return total;
}

/** Check digit for the first nine digits of an NPI. */
export function npiCheckDigit(firstNine: string): number {
  if (!/^\d{9}$/.test(firstNine)) throw new Error("need exactly nine digits");
  // The 80840 prefix contributes a constant 24 to the Luhn sum.
  const total = 24 + luhnSum(firstNine);
  return (10 - (total % 10)) % 10;
}

export interface NpiResult {
  readonly valid: boolean;
  readonly reason: string;
}

/** Validate a 10-digit NPI. */
export function validateNpi(npi: string): NpiResult {
  const cleaned = npi.trim();
  if (!/^\d+$/.test(cleaned)) return { valid: false, reason: "An NPI contains only digits." };
  if (cleaned.length !== 10) {
    return { valid: false, reason: `An NPI has 10 digits; this one has ${cleaned.length}.` };
  }
  if (cleaned[0] !== "1" && cleaned[0] !== "2") {
    return { valid: false, reason: "An NPI starts with 1 (individual) or 2 (organization)." };
  }
  const expected = npiCheckDigit(cleaned.slice(0, 9));
  if (Number(cleaned[9]) !== expected) {
    return { valid: false, reason: `Check digit should be ${expected}, not ${cleaned[9]}.` };
  }
  return { valid: true, reason: "Valid NPI check digit." };
}
