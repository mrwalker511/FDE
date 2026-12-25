from __future__ import annotations

from types import SimpleNamespace
from typing import Any

import pytest

from fdekit.llm import ClaudeClient, FakeClient, LLMRefusalError, estimate_cost


class RecordingMessages:
    def __init__(self, response: Any) -> None:
        self.response = response
        self.kwargs: dict[str, Any] = {}

    def create(self, **kwargs: Any) -> Any:
        self.kwargs = kwargs
        return self.response


def sdk_response(stop_reason: str = "end_turn") -> Any:
    return SimpleNamespace(
        model="claude-opus-5-6",
        stop_reason=stop_reason,
        content=[
            SimpleNamespace(type="thinking", thinking=""),
            SimpleNamespace(type="text", text="wrong_"),
            SimpleNamespace(type="text", text="code"),
        ],
        usage=SimpleNamespace(input_tokens=1_000_000, output_tokens=100_000),
    )


def fake_sdk(response: Any) -> Any:
    beta = RecordingMessages(response)
    plain = RecordingMessages(response)
    return SimpleNamespace(beta=SimpleNamespace(messages=beta), messages=plain)


def test_claude_client_sends_fallbacks_and_reads_text_and_cost() -> None:
    sdk = fake_sdk(sdk_response())
    client = ClaudeClient("claude-opus-5-6", effort="low", sdk_client=sdk)
    result = client.complete("classify this", system="be brief")
    sent = sdk.beta.messages.kwargs
    assert sent["fallbacks"] == "default"
    assert sent["betas"] == ["server-side-fallback-2026-07-01"]
    assert sent["output_config"] == {"effort": "low"}
    assert sent["system"] == "be brief"
    assert sent["messages"] == [{"role": "user", "content": "classify this"}]
    assert result.text == "wrong_code"
    assert result.cost_usd == pytest.approx(4.0 + 2.0)


def test_claude_client_without_fallbacks_uses_plain_endpoint() -> None:
    sdk = fake_sdk(sdk_response())
    ClaudeClient("claude-opus-5-6", fallbacks=False, sdk_client=sdk).complete("hi")
    assert "fallbacks" not in sdk.messages.kwargs
    assert "system" not in sdk.messages.kwargs


def test_claude_client_raises_on_refusal() -> None:
    client = ClaudeClient("claude-opus-5-6", sdk_client=fake_sdk(sdk_response("refusal")))
    with pytest.raises(LLMRefusalError):
        client.complete("hi")


def test_model_comes_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("FDEKIT_MODEL", "claude-haiku-5-5")
    assert ClaudeClient(sdk_client=fake_sdk(sdk_response())).model == "claude-haiku-5-5"


def test_default_sdk_client_is_built_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key-not-real")
    client = ClaudeClient("claude-opus-5-6", timeout_s=5, max_retries=1)
    assert client._sdk.max_retries == 1


def test_estimate_cost_unknown_model_is_zero() -> None:
    assert estimate_cost("some-other-model", 10, 10) == 0.0


def test_fake_client_cycles_replies_and_records_calls() -> None:
    fake = FakeClient(replies=["a", "b"])
    assert [fake.complete(p).text for p in ("one", "two", "three")] == ["a", "b", "a"]
    assert fake.calls == ["one", "two", "three"]
    echo = FakeClient(responder=str.upper)
    assert echo.complete("hi").text == "HI"
