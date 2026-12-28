# TS5. A front end a customer can use

*[TypeScript track](README.md) · Week 8 · Steps: [week 8, TypeScript track](../week-08.md#typescript-track) · Previous: [TS4](ts4-mcp-server.md) · Next: [TS6](ts6-shipping-typescript.md)*

**Goal:** build a small screen that lets a customer check an AI system's work, with one typed contract shared by the server and the browser.

## Lesson

### Why an FDE builds screens

Your readout this week tells an executive what the patient summaries do. The people who will use them every day, nurses and care coordinators, decide whether they trust them, and they decide by looking. A screen that shows each summary line next to the record it came from turns "trust us, the eval says 92%" into "check any line in two seconds". Screens like this are part of the full-stack work the OpenAI and Palantir posts in the [track overview](README.md#why-typescript-and-how-much) ask for. The aim here is a clear, honest screen, not a polished product.

### One contract, both ends

The demo in [toolkit-ts](../../toolkit-ts/README.md#demo-app) keeps its API contract in one file, [`src/demo/contract.ts`](../../toolkit-ts/src/demo/contract.ts): a zod schema for the request, one for the response, and the types inferred from them. The server imports it to check what comes in and what goes out. The browser imports the same file to check what comes back. Change a field in one place, and `tsc` points at every line on both sides that hasn't caught up.

Both sides still check at runtime, as in [TS3](ts3-boundary-and-evals.md): the browser can't assume the server is the same version, and the server can't assume the browser is honest. The server also checks its own output before sending it: a model reply that drifts from the contract becomes an HTTP 502 with a plain message, not a broken screen.

### React in one page

React builds a page from components, functions that return markup from their props and state. The React docs' [Thinking in React](https://react.dev/learn/thinking-in-react) gives the order to build one: "Break the UI into a component hierarchy", "Build a static version", "Find the minimal but complete representation of UI state", "Identify where your state should live", and "Add inverse data flow". [`web/src/App.tsx`](../../toolkit-ts/web/src/App.tsx) is that order on a small scale: one component, three pieces of state (the letter, the result, whether a request is running), and an event handler that sets them.

Model the result as a discriminated union, `{ kind: "ok"; data } | { kind: "error"; message }`, as [`web/src/api.ts`](../../toolkit-ts/web/src/api.ts) does. The screen then renders by switching on `kind`, and TypeScript won't let it read `data` on an error.

[Vite](https://vite.dev/guide/) is the build tool. It has two parts, a dev server and a build command. In development it serves the page and forwards `/api` to the demo server; `npm run web:build` writes static files to `web/dist`, which the demo server then serves.

### Accessible by default

Use real form elements with labels, and announce results to screen readers. WCAG 2.2 success criterion 4.1.3 asks that status messages "can be programmatically determined through role or properties" so they're read out "without receiving focus" ([Understanding SC 4.1.3](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)). The demo puts results in an `aria-live="polite"` region and errors in `role="alert"`. Use `alert` only for errors: the same page lists using it for content that isn't important or time-sensitive as a failure.

### Show the evidence, label the data

Every result on the demo shows the sentence it relied on and which system produced it (keyword baseline or Claude). Every page says "Synthetic data only. Not for clinical or billing use." Do the same on yours: a customer should never wonder whether the screen holds real patients.

## Worked example: one request, end to end

Follow a click on **Sort this letter** through the code.

1. **The form submits.** `onSubmit` in `App.tsx` stops the page reload, sets `busy`, and awaits `classify(letter)`.
2. **The browser client sends and checks.** `classify` in `web/src/api.ts` POSTs JSON to `/api/classify`. On a 200 it parses the body with `ClassifyResponse.safeParse`; on any other status it reads `{ error }`. A network failure, a server error and a body the page doesn't understand each become `{ kind: "error", message }` with a sentence a person can act on.
3. **The server checks the request.** `makeHandler` in `src/demo/api.ts` parses the body with `ClassifyRequest`. A letter under 20 characters gets a 400 with the schema's own message, "Paste the whole letter (at least 20 characters).", which the page shows as is.
4. **The server checks its own answer.** It runs the classifier, then `ClassifyResponse.parse` on the result. If the model invented a label, that's a 502, logged on the server.
5. **The page renders by kind.** `result.kind === "ok"` shows the plain-English label from `LABEL_TEXT` and the quote; `"error"` shows the message in an alert.

The tests in [`tests/demo.test.ts`](../../toolkit-ts/tests/demo.test.ts) wire the browser client's `fetch` straight into the server handler, so one test covers both ends of the contract without a browser.

## Self-check

1. Why does the server validate its own response before sending it?

    <details><summary>Answer</summary>

    The classifier may be a model, and its reply can drift from the contract. Checking on the way out turns that into a clear 502 and a server log, instead of a broken screen or wrong data in front of a user.

    </details>

2. The browser and server share `contract.ts`. Why does the browser still run `safeParse` on the response?

    <details><summary>Answer</summary>

    Shared types only prove the code agreed when it was compiled. A deployed server can be a different version, a proxy can return an error page, and types are erased at runtime. Only a runtime check proves what actually arrived.

    </details>

3. What's wrong with `const [data, setData] = useState<any>(null)` plus a separate `error` state?

    <details><summary>Answer</summary>

    It allows impossible states, such as data and an error at once, and `any` turns off checking. A discriminated union `{ kind: "ok"; data } | { kind: "error"; message }` makes only the real states possible, and the screen renders by switching on `kind`.

    </details>

4. Why put results in an `aria-live` region and errors in `role="alert"`?

    <details><summary>Answer</summary>

    So screen readers announce them without moving focus, which WCAG 2.2 SC 4.1.3 asks for. `alert` is assertive, so it's kept for errors; using it for routine updates is listed as a failure.

    </details>

5. A nurse says the summaries look right but she doesn't trust them. What does the review screen change?

    <details><summary>Answer</summary>

    She can check any line against its source record in seconds, so trust comes from her own spot checks, not from a score she didn't see computed. Her disagreements also become labeled cases for the eval set.

    </details>
