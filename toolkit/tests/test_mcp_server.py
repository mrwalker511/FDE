from __future__ import annotations

import anyio
import pytest
from mcp import Client

from fdekit.mcp_server import server
from fdekit.mcp_server.server import mcp


def test_server_lists_the_example_tool_with_a_description() -> None:
    async def run() -> None:
        async with Client(mcp) as client:
            tools = (await client.list_tools()).tools
            assert [t.name for t in tools] == ["validate_npi"]
            assert "National Provider Identifier" in (tools[0].description or "")
            assert tools[0].input_schema["required"] == ["npi"]

    anyio.run(run)


@pytest.mark.parametrize(("npi", "valid"), [("1234567893", True), ("1234567890", False)])
def test_validate_npi_tool_returns_structured_result(npi: str, valid: bool) -> None:
    async def run() -> None:
        async with Client(mcp) as client:
            result = await client.call_tool("validate_npi", {"npi": npi})
            assert not result.is_error
            assert result.structured_content is not None
            assert result.structured_content["valid"] is valid
            assert result.structured_content["npi"] == npi

    anyio.run(run)


def test_main_picks_transport_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[tuple[tuple[object, ...], dict[str, object]]] = []
    monkeypatch.setattr(mcp, "run", lambda *a, **k: calls.append((a, k)))

    monkeypatch.delenv("FDEKIT_MCP_TRANSPORT", raising=False)
    server.main()
    monkeypatch.setenv("FDEKIT_MCP_TRANSPORT", "streamable-http")
    monkeypatch.setenv("HOST", "0.0.0.0")
    monkeypatch.setenv("PORT", "9000")
    server.main()
    assert calls == [
        ((), {}),
        (
            ("streamable-http",),
            {"host": "0.0.0.0", "port": 9000, "stateless_http": True},
        ),
    ]

    monkeypatch.setenv("FDEKIT_MCP_TRANSPORT", "carrier-pigeon")
    with pytest.raises(SystemExit):
        server.main()
