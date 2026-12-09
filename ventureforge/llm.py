"""Thin wrapper around the Anthropic Messages API used by every VentureForge stage.

Each stage is one streamed request to Claude with server-side web search and web
fetch. Anthropic runs those tools, so there is no client-side tool loop: we only
have to resume a turn when the server pauses it (``pause_turn``).
"""

from __future__ import annotations

import json
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

import anthropic

DEFAULT_MODEL = "claude-opus-5-5"

# Approximate list prices (USD per 1M tokens) used only for the cost estimate
# printed at the end of a run. Check https://www.anthropic.com/pricing for current rates.
PRICING = {
    "claude-opus-5-5": (4.00, 20.00),
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-fable-5-2": (8.00, 40.00),
}
WEB_SEARCH_PRICE_PER_1K = 10.00
# Models that support fast mode (speed="fast"), which bills tokens at 2x the standard rate.
FAST_MODELS = ("claude-opus-5-5", "claude-fable-5-2")
FAST_PRICE_MULTIPLIER = 2.0

EFFORTS = ("low", "medium", "high", "xhigh", "max")
FALLBACK_BETA = "server-side-fallback-2026-07-01"
MAX_RESUMES = 8


def is_fatal(exc: BaseException) -> bool:
    """Errors that will fail every remaining stage too (auth, billing), so stop the run."""
    if isinstance(exc, (anthropic.AuthenticationError, anthropic.PermissionDeniedError)):
        return True
    return bool(isinstance(exc, anthropic.APIStatusError) and "credit balance" in str(exc).lower())


class StageRefused(RuntimeError):
    """Raised when the model declines a request (stop_reason == "refusal")."""


@dataclass
class Usage:
    input_tokens: int = 0
    output_tokens: int = 0
    cache_read_tokens: int = 0
    web_searches: int = 0
    web_fetches: int = 0
    seconds: float = 0.0
    fast: bool = False

    def add(self, other: Usage) -> None:
        for name in self.__dataclass_fields__:
            if name == "fast":
                self.fast = self.fast or other.fast
            else:
                setattr(self, name, getattr(self, name) + getattr(other, name))

    def cost(self, model: str) -> float:
        inp, out = PRICING.get(model, PRICING[DEFAULT_MODEL])
        if self.fast:
            inp, out = inp * FAST_PRICE_MULTIPLIER, out * FAST_PRICE_MULTIPLIER
        return (
            self.input_tokens * inp / 1e6
            + self.cache_read_tokens * inp * 0.05 / 1e6
            + self.output_tokens * out / 1e6
            + self.web_searches * WEB_SEARCH_PRICE_PER_1K / 1000
        )


@dataclass
class StageResult:
    text: str
    sources: list[dict[str, str]] = field(default_factory=list)
    usage: Usage = field(default_factory=Usage)
    data: Any = None  # parsed JSON for structured stages


class LLM:
    """Runs one research stage against Claude."""

    def __init__(
        self,
        model: str = DEFAULT_MODEL,
        effort: str = "high",
        use_fallbacks: bool = True,
        fast: bool = False,
        client: anthropic.Anthropic | None = None,
    ) -> None:
        if fast and model not in FAST_MODELS:
            raise ValueError(f"Fast mode is only available on: {', '.join(FAST_MODELS)}")
        self.fast = fast
        self.model = model
        self.effort = effort
        self.use_fallbacks = use_fallbacks
        self.client = client or anthropic.Anthropic(max_retries=4)

    def run(
        self,
        system: str,
        prompt: str,
        *,
        web: bool = True,
        max_searches: int = 8,
        json_schema: dict | None = None,
        max_tokens: int = 64000,
        on_event: Callable[[str], None] | None = None,
    ) -> StageResult:
        output_config: dict[str, Any] = {"effort": self.effort}
        if json_schema is not None:
            output_config["format"] = {"type": "json_schema", "schema": json_schema}

        params: dict[str, Any] = {
            "model": self.model,
            "max_tokens": max_tokens,
            "system": system,
            "thinking": {"type": "adaptive"},
            "output_config": output_config,
            # Server-side search runs several sampling iterations over the same growing
            # prefix; automatic caching lets later iterations read it at cache prices.
            "cache_control": {"type": "ephemeral"},
        }
        if web:
            params["tools"] = [
                {"type": "web_search_20260318", "name": "web_search", "max_uses": max_searches},
                {"type": "web_fetch_20260318", "name": "web_fetch", "max_uses": max(2, max_searches // 2)},
            ]
        if self.fast:
            # Up to ~2.5x faster output at premium pricing.
            params["speed"] = "fast"
        if self.use_fallbacks:
            # On a safety decline, the API retries on a suitable fallback model in the same call.
            params["betas"] = [FALLBACK_BETA]
            params["fallbacks"] = "default"

        messages: list[dict[str, Any]] = [{"role": "user", "content": prompt}]
        usage = Usage(fast=self.fast)
        texts: list[str] = []
        sources: dict[str, str] = {}
        started = time.monotonic()

        for _ in range(MAX_RESUMES + 1):
            with self.client.beta.messages.stream(messages=messages, **params) as stream:
                msg = stream.get_final_message()

            _accumulate_usage(usage, msg)
            for block in msg.content:
                btype = getattr(block, "type", None)
                if btype == "text":
                    texts.append(block.text)
                    for cit in getattr(block, "citations", None) or []:
                        url = getattr(cit, "url", None)
                        if url:
                            sources.setdefault(url, getattr(cit, "title", None) or url)
                elif btype == "web_search_tool_result":
                    content = getattr(block, "content", None)
                    if isinstance(content, list):  # an error result is an object, not a list
                        for r in content:
                            url = getattr(r, "url", None)
                            if url:
                                sources.setdefault(url, getattr(r, "title", None) or url)
                elif btype == "server_tool_use" and on_event:
                    q = (getattr(block, "input", None) or {}).get("query") or (getattr(block, "input", None) or {}).get(
                        "url"
                    )
                    if q:
                        on_event(f"{block.name}: {q}")

            if msg.stop_reason == "refusal":
                details = getattr(msg, "stop_details", None)
                raise StageRefused(
                    f"Claude declined this stage ({getattr(details, 'category', None)}): "
                    f"{getattr(details, 'explanation', '')}"
                )
            if msg.stop_reason == "pause_turn":
                # Long server-tool turn: send it back so the server continues where it stopped.
                messages.append({"role": "assistant", "content": msg.content})
                container = getattr(msg, "container", None)
                if container is not None:
                    params["container"] = container.id
                continue
            break

        usage.seconds = time.monotonic() - started
        text = "\n".join(t for t in texts if t).strip()
        data = None
        if json_schema is not None:
            data = json.loads(text)
        return StageResult(
            text=text,
            sources=[{"url": u, "title": t} for u, t in sources.items()],
            usage=usage,
            data=data,
        )


def _accumulate_usage(usage: Usage, msg: Any) -> None:
    u = getattr(msg, "usage", None)
    if u is None:
        return
    usage.input_tokens += (getattr(u, "input_tokens", 0) or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0)
    usage.cache_read_tokens += getattr(u, "cache_read_input_tokens", 0) or 0
    usage.output_tokens += getattr(u, "output_tokens", 0) or 0
    stu = getattr(u, "server_tool_use", None)
    if stu is not None:
        usage.web_searches += getattr(stu, "web_search_requests", 0) or 0
        usage.web_fetches += getattr(stu, "web_fetch_requests", 0) or 0
