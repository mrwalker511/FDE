# Drill 1: parse claim events from an untrusted feed

*Part of the [TypeScript drills](../README.md)* · About 40 minutes as a timed round · Skills: `unknown`, narrowing, discriminated unions, exhaustive checks ([TS1](../../../course/typescript/ts1-for-python-developers.md))

A clearinghouse sends your customer a feed of claim events as JSON. Turn it into typed values, and turn anything else into an error a person can read. No libraries: the point is to see what a schema library does for you.

Edit `events.ts`. Run one stage at a time:

```bash
npx vitest run 01_parse_events -t stage1
```

## Stage 1: two kinds of event (about 10 minutes)

`parseEvent(raw: unknown): ClaimEvent` accepts:

- `{ kind: "submitted", claimId, amountCents }` and `{ kind: "denied", claimId, reason }`.
- `claimId` and `reason` are non-empty strings. `amountCents` is a whole number, 0 or more. Money is in cents because JavaScript numbers are floats.
- Fields it doesn't know are dropped from the result.
- Anything else throws `EventError` with a message that names the problem field (or says `unknown kind`, or that the event must be an object).

## Stage 2: two more kinds (about 10 minutes)

Add `{ kind: "paid", claimId, amountCents, paidOn }`, where `paidOn` is a real date as `YYYY-MM-DD` (so `2027-02-30` is rejected), and `{ kind: "appealed", claimId, level }`, where `level` is the number 1 or 2. Extend the `ClaimEvent` type first, and let the compiler show you what else needs to change.

## Stage 3: a whole batch (about 10 minutes)

`parseBatch(text: string)` parses a JSON array and returns `{ events, errors }`: the good events in order, and `{ index, message }` for each bad one. One bad event doesn't stop the rest. Invalid JSON, or JSON that isn't an array, is a single error at index `-1`.

## Stage 4: status and description (about 10 minutes)

- `claimStatus(events)` returns the claim's current status after its events in order. A claim starts with `submitted`. Legal moves: submitted to denied or paid, denied to appealed, appealed to paid or denied. Paid is final. Throw `EventError` for no events, a first event that isn't `submitted`, an illegal move (name both statuses, as in `can't go from paid to denied`) and events for more than one claim.
- `describe(event)` returns one line for a person, such as `Claim c1 submitted for $1.00`. The tests show all four formats. Use a `switch` with a `never` check in the default case, so a fifth kind of event would be a compile error here.

## What the interviewer is watching

- Did you start from `unknown`, and avoid `as` casts that skip a check?
- Did the stage 2 change go through the type first, so the compiler found the rest?
- In stage 3, did you catch only `EventError`, so a real bug still crashes?
- Could you say why the transitions are data (a table) rather than nested `if`s?

Reference answer: `../solutions/events.ts`.
