"""A small Claude client wrapper with cost logging, plus a fake client for tests.

Every engagement needs the same few things from an LLM call: a model name from config,
timeouts and retries, token counts and an estimated cost for the eval report, and a fake
that tests can use without a network or an API key. This module gives you all four.

Credentials come from the environment, never from code: run `ant auth login` or set
ANTHROPIC_API_KEY. The model comes from FDEKIT_MODEL.
"""

from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from typing import Any, Protocol

DEFAULT_MODEL = "claude-opus-5-6"

# USD per million tokens (input, output). Check current prices before quoting a customer.
PRICES_PER_MTOK: dict[str, tuple[float, float]] = {
    "claude-opus-5-6": (4.00, 20.00),
    "claude-opus-5-5": (4.00, 20.00),
    "claude-sonnet-5-6": (2.00, 10.00),
    "claude-haiku-5-5": (0.10, 0.50),
}


class LLMRefusalError(RuntimeError):
    """Raised when the model (and any fallback) declined the request."""


@dataclass(frozen=True)
class LLMResponse:
    text: str
    model: str
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0
    stop_reason: str | None = None


class LLMClient(Protocol):
    def complete(self, prompt: str, *, system: str | None = None) -> LLMResponse: ...


def estimate_cost(model: str, input_tokens: int, output_tokens: int) -> float:
    """Estimated USD cost, or 0.0 when the model is not in the price table."""
    price = PRICES_PER_MTOK.get(model)
    if price is None:
        return 0.0
    return (input_tokens * price[0] + output_tokens * price[1]) / 1_000_000


class ClaudeClient:
    """Thin wrapper over the official Anthropic SDK.

    The SDK already retries rate limits and transient errors (`max_retries`), so this class
    does not add its own retry loop. Server-side refusal fallbacks are on by default; turn
    them off with `fallbacks=False` on platforms that don't support them (Claude Platform on
    AWS, Bedrock, Vertex, Foundry). They are a beta, and Anthropic's HIPAA eligibility table
    doesn't list them, so for PHI confirm your BAA covers them or turn them off.
    """

    def __init__(
        self,
        model: str | None = None,
        *,
        max_tokens: int = 16000,
        effort: str = "medium",
        timeout_s: float = 120.0,
        max_retries: int = 3,
        fallbacks: bool = True,
        sdk_client: Any | None = None,
    ) -> None:
        self.model = model or os.environ.get("FDEKIT_MODEL", DEFAULT_MODEL)
        self.max_tokens = max_tokens
        self.effort = effort
        self.fallbacks = fallbacks
        if sdk_client is None:
            import anthropic

            sdk_client = anthropic.Anthropic(timeout=timeout_s, max_retries=max_retries)
        self._sdk = sdk_client

    def complete(self, prompt: str, *, system: str | None = None) -> LLMResponse:
        kwargs: dict[str, Any] = {
            "model": self.model,
            "max_tokens": self.max_tokens,
            "output_config": {"effort": self.effort},
            "messages": [{"role": "user", "content": prompt}],
        }
        if system:
            kwargs["system"] = system
        if self.fallbacks:
            kwargs["betas"] = ["server-side-fallback-2026-07-01"]
            kwargs["fallbacks"] = "default"
            response = self._sdk.beta.messages.create(**kwargs)
        else:
            response = self._sdk.messages.create(**kwargs)

        if response.stop_reason == "refusal":
            raise LLMRefusalError(f"Model declined the request ({response.model})")
        text = "".join(
            getattr(block, "text", "") for block in response.content if block.type == "text"
        )
        usage = response.usage
        return LLMResponse(
            text=text,
            model=response.model,
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            cost_usd=estimate_cost(response.model, usage.input_tokens, usage.output_tokens),
            stop_reason=response.stop_reason,
        )


@dataclass
class FakeClient:
    """Returns canned replies so tests and CI never call the API.

    `replies` is cycled in order; `responder` (if given) builds a reply from the prompt.
    Every prompt is recorded in `calls` so tests can assert on what was sent.
    """

    replies: Sequence[str] = ("ok",)
    responder: Callable[[str], str] | None = None
    model: str = "fake-model"
    calls: list[str] = field(default_factory=list)

    def complete(self, prompt: str, *, system: str | None = None) -> LLMResponse:
        self.calls.append(prompt)
        if self.responder is not None:
            text = self.responder(prompt)
        else:
            text = self.replies[(len(self.calls) - 1) % len(self.replies)]
        return LLMResponse(
            text=text,
            model=self.model,
            input_tokens=len(prompt.split()),
            output_tokens=len(text.split()),
            stop_reason="end_turn",
        )
