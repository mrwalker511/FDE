import { useState, type FormEvent } from "react";
import { LABEL_TEXT } from "../../src/demo/contract.ts";
import { classify, type Result } from "./api.ts";

const SAMPLE =
  "Claim 4471 is denied. The submitted records do not include the operative report required " +
  "for CPT 27447. Please resubmit with complete documentation.";

export function App() {
  const [letter, setLetter] = useState(SAMPLE);
  const [result, setResult] = useState<Result | null>(null);
  const [busy, setBusy] = useState(false);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    setBusy(true);
    setResult(await classify(letter));
    setBusy(false);
  }

  return (
    <main style={{ maxWidth: 720, margin: "2rem auto", fontFamily: "system-ui, sans-serif", lineHeight: 1.5 }}>
      <h1>Denial letter triage</h1>
      <p>
        Paste a payer denial letter. The demo sorts it into a denial reason and shows the sentence it
        relied on. <strong>Synthetic data only. Not for clinical or billing use.</strong>
      </p>
      <form onSubmit={onSubmit}>
        <label htmlFor="letter">Denial letter</label>
        <textarea
          id="letter"
          rows={8}
          style={{ width: "100%", display: "block", margin: "0.5rem 0" }}
          value={letter}
          onChange={(e) => setLetter(e.target.value)}
        />
        <button type="submit" disabled={busy}>
          {busy ? "Sorting..." : "Sort this letter"}
        </button>
      </form>
      <section aria-live="polite" style={{ marginTop: "1.5rem" }}>
        {result?.kind === "ok" && (
          <div>
            <h2>{LABEL_TEXT[result.data.label]}</h2>
            <blockquote style={{ borderLeft: "4px solid #888", margin: 0, paddingLeft: "1rem" }}>
              {result.data.quote}
            </blockquote>
            <p>
              <small>Sorted by the {result.data.source === "claude" ? "Claude classifier" : "keyword baseline"}.</small>
            </p>
          </div>
        )}
        {result?.kind === "error" && <p role="alert">{result.message}</p>}
      </section>
    </main>
  );
}
