/**
 * Tracing for the demo, with OpenTelemetry.
 *
 * The Anthropic SDK emits an `anthropic.messages.create` span for every call, carrying the
 * model, token counts and stop reason, as soon as the app registers a tracer provider.
 * https://platform.claude.com/docs/en/api/opentelemetry/spans
 *
 * This file registers one, wraps each API request in a span of its own so the SDK's span
 * nests under it, and writes finished spans as JSON lines in the shape that
 * interview-prep/coding/11_trace_costs reads. In production, export to your backend with
 * an OTLP exporter and a BatchSpanProcessor instead.
 */
import { appendFileSync } from "node:fs";
import { context, propagation, SpanStatusCode, trace } from "@opentelemetry/api";
import { AsyncLocalStorageContextManager } from "@opentelemetry/context-async-hooks";
import {
  CompositePropagator,
  type ExportResult,
  ExportResultCode,
  hrTimeToNanoseconds,
  W3CBaggagePropagator,
  W3CTraceContextPropagator,
} from "@opentelemetry/core";
import { type ReadableSpan, SimpleSpanProcessor, type SpanExporter, TracerProvider } from "@opentelemetry/sdk-trace";

export interface SpanRecord {
  trace_id: string;
  span_id: string;
  parent_span_id: string | null;
  name: string;
  start_time_unix_nano: number;
  end_time_unix_nano: number;
  status: "UNSET" | "OK" | "ERROR";
  attributes: Record<string, unknown>;
}

const STATUS = { [SpanStatusCode.UNSET]: "UNSET", [SpanStatusCode.OK]: "OK", [SpanStatusCode.ERROR]: "ERROR" } as const;

export function toRecord(span: ReadableSpan): SpanRecord {
  return {
    trace_id: span.spanContext().traceId,
    span_id: span.spanContext().spanId,
    parent_span_id: span.parentSpanContext?.spanId ?? null,
    name: span.name,
    start_time_unix_nano: hrTimeToNanoseconds(span.startTime),
    end_time_unix_nano: hrTimeToNanoseconds(span.endTime),
    status: STATUS[span.status.code],
    attributes: { ...span.attributes },
  };
}

/** Appends one JSON line per finished span. Fine for a demo; not for production traffic. */
export class JsonlSpanExporter implements SpanExporter {
  readonly file: string;
  constructor(file: string) {
    this.file = file;
  }
  export(spans: ReadableSpan[], done: (result: ExportResult) => void): void {
    try {
      appendFileSync(this.file, spans.map((s) => JSON.stringify(toRecord(s)) + "\n").join(""));
      done({ code: ExportResultCode.SUCCESS });
    } catch (error) {
      done({ code: ExportResultCode.FAILED, error: error as Error });
    }
  }
  async shutdown(): Promise<void> {}
}

/** Register a tracer provider before the first Claude call, so the SDK's spans are recorded. */
export function startTracing(exporter: SpanExporter): TracerProvider {
  const provider = new TracerProvider({ spanProcessors: [new SimpleSpanProcessor({ exporter })] });
  trace.setGlobalTracerProvider(provider);
  // Lets the SDK's span nest under the request span that is active when it's called.
  context.setGlobalContextManager(new AsyncLocalStorageContextManager());
  // The SDK sends trace context to the API with whatever propagator is registered.
  propagation.setGlobalPropagator(
    new CompositePropagator({ propagators: [new W3CTraceContextPropagator(), new W3CBaggagePropagator()] }),
  );
  return provider;
}

type Handler = (request: Request) => Promise<Response>;

/** Wrap a request handler so each request is one trace, named like "POST /api/classify". */
export function traced(handler: Handler): Handler {
  const tracer = trace.getTracer("fdekit-demo");
  return (request) => {
    const route = new URL(request.url).pathname;
    return tracer.startActiveSpan(`${request.method} ${route}`, async (span) => {
      span.setAttributes({ "http.request.method": request.method, "http.route": route });
      try {
        const response = await handler(request);
        span.setAttribute("http.response.status_code", response.status);
        span.setStatus({ code: response.status >= 500 ? SpanStatusCode.ERROR : SpanStatusCode.OK });
        return response;
      } catch (error) {
        span.setStatus({ code: SpanStatusCode.ERROR });
        throw error;
      } finally {
        span.end();
      }
    });
  };
}
