#!/usr/bin/env bash
# Smoke test a running MCP server over HTTP with the 2026-07-28 protocol: no initialize
# handshake, one self-contained POST per request. Exits 1 unless both calls succeed.
#   scripts/smoke-mcp.sh http://127.0.0.1:8000/mcp
set -euo pipefail
URL="${1:-http://127.0.0.1:8000/mcp}"
meta='"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}'
call() {
  curl -sf -X POST "$URL" \
    -H 'content-type: application/json' -H 'accept: application/json, text/event-stream' \
    -H 'mcp-protocol-version: 2026-07-28' -H "mcp-method: $1" ${3:+-H "mcp-name: $3"} \
    -d "$2"
}
for i in $(seq 1 20); do
  call server/discover "{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"server/discover\",\"params\":{$meta}}" \
    | grep -q supportedVersions && break
  [ "$i" = 20 ] && { echo "server/discover never answered" >&2; exit 1; }
  sleep 1
done
call tools/call "{\"jsonrpc\":\"2.0\",\"id\":2,\"method\":\"tools/call\",\"params\":{\"name\":\"validate_npi\",\"arguments\":{\"npi\":\"1234567893\"},$meta}}" validate_npi \
  | grep -q '"valid":true' || { echo "validate_npi failed" >&2; exit 1; }
echo "MCP server answered server/discover and validate_npi"
