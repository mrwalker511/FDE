# TS3. Data at the boundary, and the eval gate

*[TypeScript track](README.md) · Week 4 · Steps: [week 4, TypeScript track](../week-04.md#typescript-track) · Previous: [TS2](ts2-typed-claude-client.md) · Next: [TS4](ts4-mcp-server.md)*

**Goal:** check every piece of outside data with a schema, and run project 2's eval in TypeScript so it agrees with the Python one, case by case.

## Lesson

### Types vanish, so check at the edges

TypeScript's types are erased once the code is checked; "the resulting plain JS code has no type information" ([TypeScript for the New Programmer](https://www.typescriptlang.org/docs/handbook/typescript-from-scratch.html)). So a line like `const rows = JSON.parse(text) as Case[]` is a promise you've made to the checker, not a check. If the file has a typo, the program carries on with bad data and fails somewhere far away.

The fix is to check data where it enters your program: a file, an HTTP request, a model's reply, a database row. Everywhere inside that boundary can then trust its types.

### Parse, don't validate

Alexis King's essay [Parse, don't validate](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/) puts the difference this way: "the difference between validation and parsing lies almost entirely in how information is preserved." A validator answers yes or no and throws the answer away. A parser returns a value whose type records what it checked. `isCase(row): boolean` is a validator; `parseCase(row: unknown): Case` is a parser, and after calling it the rest of the program can't forget that the row was checked.

### Zod: one schema, a runtime check and a type

[Zod](https://zod.dev/) is a "TypeScript-first validation library". You write a schema once, and get both a runtime parser and a static type from it:

```ts
import * as z from "zod";

const CaseSchema = z.object({
  id: z.coerce.string(),
  input: z.unknown(),
  expected: z.unknown().optional(),
  tags: z.array(z.coerce.string()).default([]),
  split: z.string().default("dev"),
});
type Case = z.infer<typeof CaseSchema>; // the type comes from the schema, so they can't drift

const result = CaseSchema.safeParse(JSON.parse(line));
if (!result.success) throw new Error(result.error.issues[0]?.message);
result.data.tags; // string[], with the default filled in
```

`safeParse` returns a discriminated union, `{ success: true, data }` or `{ success: false, error }`, so the checker makes you handle the failure. Use `.parse()` only where a throw is what you want.

[`src/evals/dataset.ts`](../../toolkit-ts/src/evals/dataset.ts) uses this schema, plus a `metadata` field: every line of a JSONL file is parsed into a `Case`, and a bad line becomes an error with the file name and line number.

### Concurrency without a thread pool

The Python runner uses a thread pool. Node runs your code on one thread, and waiting on the network doesn't block it, so the TypeScript runner just keeps a few Promises in flight. `mapLimit` in [`src/evals/runner.ts`](../../toolkit-ts/src/evals/runner.ts) starts `limit` workers that each pull the next case until none are left, and writes each result to its index, so results come back in dataset order. `Promise.all` waits for all the workers. Calling `Promise.all` on all 500 cases at once would send 500 API requests together and hit the rate limit, which is why there's a limit.

### Two harnesses, one answer

When a customer's stack is TypeScript, you'll often rebuild in TypeScript an eval you first wrote in Python. The danger is that the two quietly disagree, and the score you report depends on which one you ran. The toolkit's `--replay` option answers that: it rescores the outputs saved in a trace file, Python's or TypeScript's, without calling a model. Same outputs, two harnesses: the per-case results should match exactly. If they don't, one of the scorers has a bug, and now you know which case shows it.

## Worked example: replaying a Python trace in TypeScript

From `toolkit/`, run the Python eval and keep its trace:

```bash
cd ~/code/FDE/toolkit && make eval
ls runs/   # e.g. 20261228T190000Z-denials.jsonl
```

Each line has a `case_id` and the `output`. Now rescore the same outputs in TypeScript:

```bash
cd ~/code/FDE/toolkit-ts
node src/evals/cli.ts --dataset examples/denials/cases.jsonl \
  --replay ../toolkit/runs/<that file>.jsonl --scorer exact_match --threshold 0.8
```

Both print `93.8% (15/16)`, and both list the same failing case. `replayTarget` maps each case's input back to its `case_id`, looks up the saved output and returns it; a case with no saved output fails with "no saved output", so a short trace can't pass by accident. The test "rescores a saved trace" in [`tests/evals.test.ts`](../../toolkit-ts/tests/evals.test.ts) checks this with a trace written in the Python format.

## Build: project 2's eval in TypeScript

You'll copy the toolkit into project 2 and port the code checks you wrote in Python this week, then prove the two harnesses agree on project 2's own outputs. The steps are in [week 4](../week-04.md#typescript-track).

## Self-check

1. `const rows = JSON.parse(text) as Case[]` compiles. What's wrong with it?

    <details><summary>Answer</summary>

    The cast checks nothing at runtime. If the file has a missing field or a wrong type, the program carries on with bad data. Parse it with a schema, which fails loudly at the line that's wrong.

    </details>

2. What's the difference between `isCase(row): boolean` and `parseCase(row: unknown): Case`?

    <details><summary>Answer</summary>

    The first is a validator: it answers yes or no and the caller still holds an unchecked value. The second is a parser: it returns a value whose type records that it was checked, so the rest of the code can rely on it.

    </details>

3. Why does `mapLimit` exist when `Promise.all(cases.map(run))` is one line?

    <details><summary>Answer</summary>

    `Promise.all` over every case starts them all at once, which floods the API and hits rate limits. `mapLimit` keeps only a few in flight and still returns results in order.

    </details>

4. The Python eval says 28 of 30 pass and the TypeScript one, replaying the same trace, says 27. What do you do?

    <details><summary>Answer</summary>

    Find the case where they differ: it's in both reports' failure tables. The outputs are identical, so the difference is in a scorer. Read both scorers' code for that case, fix the one that's wrong, and add that case to its tests.

    </details>

5. Why do the type `Case` and the schema `CaseSchema` live in one place?

    <details><summary>Answer</summary>

    `type Case = z.infer<typeof CaseSchema>` derives the type from the schema, so adding a field to one adds it to the other. A hand-written interface next to a schema drifts the first time someone edits only one of them.

    </details>
