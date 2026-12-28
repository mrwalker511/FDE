# Problem 8: read an 835 remittance

*Part of the [coding set](../README.md)* · 50 minutes · A multi-stage round in your domain, and the file under every denial question in [project 5](../../../projects/05-claims-analytics-agent/README.md). Used in [week 14](../../../course/week-14.md).

An 835 is the electronic remittance advice a payer sends back after it decides a claim: what it paid, what it adjusted, and why. `sample.835` is a synthetic one with six claims. Every name, ID and amount in it is made up. Its layout follows the public sample in [Cigna's 835 companion guide](https://www.cigna.com/sites/default/files/docs/39/5010-835-companion-guide.pdf).

Read one stage at a time and write your code in `remit.py`:

```bash
pytest 08_x12_835 -k stage1
```

## What you need to know about X12

The full 835 rules (the "TR3" implementation guide) are sold by X12 and aren't free to read. You don't need them for this problem. Payers publish free companion guides, and the CMS manual below covers the rules used here.

- **Segments and elements.** The file is a list of segments, each ended by a terminator (`~` here). Inside a segment, elements are split by a separator (`*` here). The first element names the segment: `CLP`, `SVC`, `CAS` and so on.
- **The separators are declared, not fixed.** The file starts with an `ISA` segment that is always exactly 106 characters. Its 4th character is the element separator, its 105th is the component separator (`:` here, used inside `HC:99214`), and its 106th is the segment terminator. Companion guides list these, and they differ between senders. Don't hard-code `*` and `~`.
- **`CLP` starts a claim:** `CLP*claim id*status*charge*paid*patient responsibility*...`.
- **`SVC` is a service line inside it:** `SVC*HC:procedure code*charge*paid*...`.
- **`CAS` is an adjustment:** `CAS*group*reason*amount*quantity*reason*amount*quantity...`, with up to six reason, amount and quantity sets in one segment. A `CAS` right after a `CLP` belongs to the claim. A `CAS` after an `SVC` belongs to that service line.
- **Group codes** say who owes the adjusted amount: CO (contractual obligation, the provider writes it off), PR (patient responsibility), OA (other) and PI (payer initiated) ([X12 code list](https://x12.org/codes/claim-adjustment-reason-codes)). The reason code says why, from the claim adjustment reason code list on the same page.
- **It has to balance.** CMS's manual states the rule for Medicare's remittances: the total paid equals the submitted charges plus or minus the adjustments, and it has to hold at the service, claim and provider levels ([Medicare Claims Processing Manual, chapter 22](https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/clm104c22.pdf)).
- **A $0 payment isn't status 4.** X12's own interpretation says claim status 4 (denied) is only for a patient or subscriber the payer doesn't recognize. A claim the payer processed and paid $0 on still uses 1, 2 or 3 ([X12 RFI 1423](https://x12.org/resources/requests-for-interpretation/rfi-1423-835-clp02-claim-status-code-4)). So you find denials by their adjustments, not by the status.

## Stages

1. **`delimiters(text)`** returns `(element, component, segment)` separators read from the `ISA`, and raises `ValueError` if the text doesn't start with one. **`read_segments(text)`** returns each segment as a list of elements, with line breaks and blank segments dropped.
2. **`parse_claims(text)`** returns one `Claim` per `CLP`, with its `Service` lines. Money is `Decimal`, never `float`. The procedure code is the part after the component separator.
3. Fill in the adjustments: each `CAS` goes on the claim or the service line it follows, and one `CAS` can hold several reasons.
4. **`check(claims)`** returns a `Problem` for each claim that doesn't add up: `claim_unbalanced` (charge minus paid isn't the sum of all its adjustments), `service_unbalanced` (the same for any service line), and `patient_responsibility` (the PR adjustments don't sum to the claim's patient responsibility).
5. **`adjustment_summary(claims)`** totals every adjustment by group and reason, largest first, with a plain description such as `"Contractual obligation: Not deemed a medical necessity by the payer"`. An unknown code says so instead of being dropped.

## What the interviewer is watching

- Did you read the separators from the `ISA` instead of hard-coding them?
- Did you use `Decimal` for money, and say why?
- In stage 3, did you notice an adjustment's level depends on what came before it?
- In stage 4, could you explain what an unbalanced remittance means for the billing team? (Someone has to call the payer, or the posting is wrong.)
- Did you avoid treating "paid $0" as the same thing as "status 4"?

Reference answer: `../solutions/remit.py`. HL7 v2 messages, from [problem 3](../03_hl7_timeline/README.md), use the same idea of declared separators.
