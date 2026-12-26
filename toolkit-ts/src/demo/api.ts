/**
 * The demo's API: classify a pasted denial letter and say which sentence the label rests on.
 *
 * `handle` is a web-standard function (Request in, Response out), so tests call it directly
 * and it could move to any runtime. `serve` wraps it in Node's http server and also serves
 * the built front end from web/dist.
 *
 *   node src/demo/api.ts             # keyword baseline, no API key needed
 *   DEMO_USE_CLAUDE=1 node src/demo/api.ts
 *   FDEKIT_TRACE_FILE=traces.jsonl DEMO_USE_CLAUDE=1 node src/demo/api.ts   # also record spans
 */
import { readFile } from "node:fs/promises";
import { createServer, type IncomingMessage } from "node:http";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { ClassifyRequest, ClassifyResponse, type ClassifyResponse as Classified } from "./contract.ts";
import { claudeClassifyWithQuote, keywordClassify } from "../../examples/denials/target.ts";
import { JsonlSpanExporter, startTracing, traced } from "../tracing.ts";

export type Classifier = (letter: string) => Promise<Classified>;

/** First sentence that names the reason, so the screen can show evidence, not just a label. */
export function firstSentence(letter: string): string {
  const sentences = letter.split(/(?<=[.!?])\s+/);
  return sentences.find((s) => /deni|not covered|not medically|missing|code/i.test(s)) ?? sentences[0] ?? "";
}

export const keywordClassifier: Classifier = async (letter) => ({
  label: keywordClassify(letter),
  quote: firstSentence(letter),
  source: "keyword",
});

const json = (status: number, body: unknown) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json" } });

export function makeHandler(classify: Classifier) {
  return async function handle(request: Request): Promise<Response> {
    const url = new URL(request.url);
    if (url.pathname !== "/api/classify") return json(404, { error: "not found" });
    if (request.method !== "POST") return json(405, { error: "use POST" });
    let body: unknown;
    try {
      body = await request.json();
    } catch {
      return json(400, { error: "body must be JSON" });
    }
    const parsed = ClassifyRequest.safeParse(body);
    if (!parsed.success) return json(400, { error: parsed.error.issues[0]?.message ?? "bad request" });
    try {
      // Validate our own output too: a model reply that drifts from the contract is a 502,
      // not a broken screen.
      return json(200, ClassifyResponse.parse(await classify(parsed.data.letter)));
    } catch (error) {
      console.error("classify failed:", error);
      return json(502, { error: "The classifier could not read this letter. A person should review it." });
    }
  };
}

const CONTENT_TYPES: Record<string, string> = {
  ".html": "text/html; charset=utf-8",
  ".js": "text/javascript",
  ".css": "text/css",
  ".svg": "image/svg+xml",
};

async function toRequest(req: IncomingMessage, origin: string): Promise<Request> {
  const chunks: Buffer[] = [];
  for await (const chunk of req) chunks.push(chunk as Buffer);
  const hasBody = req.method !== "GET" && req.method !== "HEAD";
  return new Request(new URL(req.url ?? "/", origin), {
    method: req.method ?? "GET",
    headers: req.headers as Record<string, string>,
    ...(hasBody ? { body: Buffer.concat(chunks) } : {}),
  });
}

export function serve(port: number, host: string, classify: Classifier, traceFile?: string) {
  if (traceFile) startTracing(new JsonlSpanExporter(traceFile));
  const handle = traceFile ? traced(makeHandler(classify)) : makeHandler(classify);
  const webRoot = fileURLToPath(new URL("../../web/dist/", import.meta.url));
  return createServer(async (req, res) => {
    const url = req.url ?? "/";
    let response: Response;
    if (url.startsWith("/api/")) {
      response = await handle(await toRequest(req, `http://${host}:${port}`));
    } else {
      const pathname = decodeURIComponent(new URL(url, "http://x").pathname);
      const file = path.resolve(webRoot, "." + (pathname === "/" ? "/index.html" : pathname));
      try {
        // Never serve a file outside web/dist, whatever the path says.
        if (!file.startsWith(webRoot)) throw new Error("outside web root");
        const type = CONTENT_TYPES[path.extname(file)] ?? "application/octet-stream";
        response = new Response(await readFile(file), { headers: { "content-type": type } });
      } catch {
        response = new Response("Build the front end first: npm run web:build", { status: 404 });
      }
    }
    res.writeHead(response.status, Object.fromEntries(response.headers));
    res.end(Buffer.from(await response.arrayBuffer()));
  }).listen(port, host, () => console.error(`Demo on http://${host}:${port}`));
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? "").href) {
  const classify: Classifier = process.env["DEMO_USE_CLAUDE"] ? claudeClassifyWithQuote : keywordClassifier;
  serve(Number(process.env["PORT"] ?? "5174"), process.env["HOST"] ?? "127.0.0.1", classify, process.env["FDEKIT_TRACE_FILE"]);
}
