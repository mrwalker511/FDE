"""An MCP server skeleton with one example tool.

Run locally over stdio (for Claude Desktop or Claude Code):

    uv run fdekit-mcp

Run over HTTP (for a container or a remote client):

    FDEKIT_MCP_TRANSPORT=streamable-http PORT=8000 uv run fdekit-mcp

To start a customer server, copy this file, rename the server, and replace the example tool.
Write each tool description for the model: say when to use the tool, what each argument
means, and what comes back. Tool descriptions move eval scores more than most code changes.
"""

from __future__ import annotations

import os
from typing import Any

from mcp.server import MCPServer

from fdekit import __version__
from fdekit.mcp_server.npi import validate_npi as _validate_npi

SERVER_NAME = os.environ.get("FDEKIT_MCP_NAME", "fde-toolkit")

mcp = MCPServer(SERVER_NAME, version=__version__)


@mcp.tool()
def validate_npi(npi: str) -> dict[str, Any]:
    """Check whether a US National Provider Identifier (NPI) is well formed.

    Use this before looking a provider up, or when a user gives you an NPI and asks whether
    it is valid. It checks length, the leading digit and the check digit locally, without
    calling the NPI Registry, so a valid result means the number is well formed, not that a
    provider with that NPI exists.

    Args:
        npi: The 10-digit NPI as a string, for example "1234567893".

    Returns:
        {"npi": the input, "valid": true or false, "reason": a one-sentence explanation}
    """
    valid, reason = _validate_npi(npi)
    return {"npi": npi, "valid": valid, "reason": reason}


def main() -> None:
    transport = os.environ.get("FDEKIT_MCP_TRANSPORT", "stdio")
    if transport == "stdio":
        mcp.run()
    elif transport == "streamable-http":
        # Stateless, so any instance behind a load balancer (Cloud Run scales out) can answer
        # any request. Clients on the 2026-07-28 protocol are stateless already; this also
        # keeps older clients from losing their session when a request lands elsewhere.
        mcp.run(
            "streamable-http",
            host=os.environ.get("HOST", "127.0.0.1"),
            port=int(os.environ.get("PORT", "8000")),
            stateless_http=True,
        )
    else:
        raise SystemExit(
            f"unknown FDEKIT_MCP_TRANSPORT {transport!r}; use stdio or streamable-http"
        )


if __name__ == "__main__":  # pragma: no cover
    main()
