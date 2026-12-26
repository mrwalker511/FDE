import { ClassifyResponse, ErrorResponse } from "../../src/demo/contract.ts";

/** The result of one request, as a discriminated union the screen can switch on. */
export type Result =
  | { kind: "ok"; data: ClassifyResponse }
  | { kind: "error"; message: string };

/** Call the API and validate what comes back. `fetchFn` is injectable for tests. */
export async function classify(letter: string, fetchFn: typeof fetch = fetch): Promise<Result> {
  let response: Response;
  try {
    response = await fetchFn("/api/classify", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ letter }),
    });
  } catch {
    return { kind: "error", message: "Couldn't reach the server. Is it running?" };
  }
  const body: unknown = await response.json().catch(() => null);
  if (response.ok) {
    const parsed = ClassifyResponse.safeParse(body);
    return parsed.success
      ? { kind: "ok", data: parsed.data }
      : { kind: "error", message: "The server sent an answer this page doesn't understand." };
  }
  const error = ErrorResponse.safeParse(body);
  return { kind: "error", message: error.success ? error.data.error : `Request failed (${response.status}).` };
}
