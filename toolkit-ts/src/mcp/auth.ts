/**
 * Bearer-token auth for the MCP server's HTTP transport.
 *
 * The MCP authorization spec treats an HTTP MCP server as an OAuth resource server: it
 * checks each request's access token, requires that the token was issued for this server
 * (its audience), answers 401 or 403 with a WWW-Authenticate challenge, and publishes
 * protected resource metadata (RFC 9728) so clients can find the authorization server.
 * https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
 *
 * The SDK's requireBearerAuth does the HTTP side. You supply a verifier. The one here
 * checks HS256 tokens signed with a shared secret, which keeps the practice setup small.
 * With a real identity provider, verify RS256 or ES256 tokens against its published keys
 * with a maintained JWT library; the checks after the signature stay the same.
 */
import { createHmac, timingSafeEqual } from "node:crypto";
import {
  type AuthInfo,
  getOAuthProtectedResourceMetadataUrl,
  type McpHandlerRequestOptions,
  OAuthError,
  OAuthErrorCode,
  type OAuthTokenVerifier,
  requireBearerAuth,
} from "@modelcontextprotocol/server";

export interface Hs256VerifierOptions {
  secret: string;
  issuer: string;
  /** This server's resource identifier, usually its public /mcp URL. */
  audience: string;
  leewaySeconds?: number;
  now?: () => number;
}

function invalid(reason: string): never {
  throw new OAuthError(OAuthErrorCode.InvalidToken, reason);
}

function decodePart(part: string | undefined): unknown {
  if (!part) invalid("malformed token");
  try {
    return JSON.parse(Buffer.from(part, "base64url").toString("utf8"));
  } catch {
    invalid("malformed token");
  }
}

export function hs256Verifier(options: Hs256VerifierOptions): OAuthTokenVerifier {
  const leeway = options.leewaySeconds ?? 60;
  const now = options.now ?? (() => Math.floor(Date.now() / 1000));
  return {
    async verifyAccessToken(token: string): Promise<AuthInfo> {
      const parts = token.split(".");
      if (parts.length !== 3) invalid("malformed token");
      const [rawHeader, rawClaims, rawSignature] = parts as [string, string, string];
      const header = decodePart(rawHeader) as { alg?: unknown };
      // Allowlist one algorithm, which also refuses "none" (RFC 8725, sections 3.1 and 3.2).
      if (header.alg !== "HS256") invalid("algorithm not allowed");
      const expected = createHmac("sha256", options.secret).update(`${rawHeader}.${rawClaims}`).digest();
      const actual = Buffer.from(rawSignature, "base64url");
      if (actual.length !== expected.length || !timingSafeEqual(actual, expected)) invalid("bad signature");

      const claims = decodePart(rawClaims) as Record<string, unknown>;
      const t = now();
      if (typeof claims["exp"] !== "number") invalid("no expiry");
      if (t >= claims["exp"] + leeway) invalid("expired");
      if (typeof claims["nbf"] === "number" && t < claims["nbf"] - leeway) invalid("not yet valid");
      if (claims["iss"] !== options.issuer) invalid("wrong issuer");
      const aud = claims["aud"];
      const audiences = Array.isArray(aud) ? aud : [aud];
      if (!audiences.includes(options.audience)) invalid("wrong audience");

      const scope = typeof claims["scope"] === "string" ? claims["scope"] : "";
      const sub = typeof claims["sub"] === "string" ? claims["sub"] : undefined;
      const clientId = typeof claims["client_id"] === "string" ? claims["client_id"] : (sub ?? "unknown");
      return {
        token,
        clientId,
        scopes: scope.split(" ").filter(Boolean),
        expiresAt: claims["exp"],
        resource: new URL(options.audience),
        extra: { sub },
      };
    },
  };
}

/** One record per request. It names who did what and what happened, never the token. */
export interface AuditEvent {
  time: string;
  subject: string | null;
  client: string | null;
  method: string | null;
  name: string | null;
  allowed: boolean;
  status: number;
}

export interface BearerAuthConfig {
  verifier: OAuthTokenVerifier;
  /** The public URL of this server's /mcp endpoint. Tokens must name it as their audience. */
  resourceUrl: URL;
  /** The authorization server that issues tokens for this server. */
  authorizationServer: string;
  requiredScopes?: string[];
  audit: (event: AuditEvent) => void;
}

interface FetchHandler {
  fetch: (request: Request, options?: McpHandlerRequestOptions) => Promise<Response>;
}

/** Wrap an MCP handler so every request needs a valid token, and every decision is logged. */
export function withBearerAuth(handler: FetchHandler, config: BearerAuthConfig): FetchHandler {
  const metadataUrl = getOAuthProtectedResourceMetadataUrl(config.resourceUrl);
  const metadataPath = new URL(metadataUrl).pathname;
  const metadata = {
    resource: config.resourceUrl.href,
    authorization_servers: [config.authorizationServer],
    scopes_supported: config.requiredScopes ?? [],
    bearer_methods_supported: ["header"],
  };
  const gate = requireBearerAuth({
    verifier: config.verifier,
    expectedResource: config.resourceUrl,
    resourceMetadataUrl: metadataUrl,
    ...(config.requiredScopes ? { requiredScopes: config.requiredScopes } : {}),
  });

  return {
    async fetch(request: Request): Promise<Response> {
      if (request.method === "GET" && new URL(request.url).pathname === metadataPath) {
        return Response.json(metadata);
      }
      const base = {
        time: new Date().toISOString(),
        method: request.headers.get("mcp-method"),
        name: request.headers.get("mcp-name"),
      };
      const auth = await gate(request);
      if (auth instanceof Response) {
        config.audit({ ...base, subject: null, client: null, allowed: false, status: auth.status });
        return auth;
      }
      const response = await handler.fetch(request, { authInfo: auth });
      const sub = auth.extra?.["sub"];
      config.audit({
        ...base,
        subject: typeof sub === "string" ? sub : null,
        client: auth.clientId,
        allowed: true,
        status: response.status,
      });
      return response;
    },
  };
}
