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
# Writes the short hand-off briefs passed between stages; cheap, no web access.
DEFAULT_SUMMARY_MODEL = "claude-sonnet-5-5"

# Approximate list prices (USD per 1M tokens) used only for the cost estimate
# printed at the end of a run. Check https://www.anthropic.com/pricing for current rates.
PRICING = {
    "claude-opus-5-5": (4.00, 20.00),
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-fable-5-2": (8.00, 40.00),
}
# Cache reads bill at a fraction of the input price; it varies by model. Cache writes (5-minute)
# bill at 1.25x input.
CACHE_READ_MULTIPLIER = {"claude-opus-5-5": 0.05, "claude-fable-5-2": 0.025}
DEFAULT_CACHE_READ_MULTIPLIER = 0.10
CACHE_WRITE_MULTIPLIER = 1.25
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
    input_tokens: int = 0  # uncached input
    output_tokens: int = 0
    cache_read_tokens: int = 0
    cache_write_tokens: int = 0
    web_searches: int = 0
    web_fetches: int = 0
    seconds: float = 0.0
    fast: bool = False
    # Spend on side requests priced at another model's rates (hand-off briefs), already in USD.
    extra_cost_usd: float = 0.0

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
        read = CACHE_READ_MULTIPLIER.get(model, DEFAULT_CACHE_READ_MULTIPLIER)
        return (
            self.input_tokens * inp / 1e6
            + self.cache_read_tokens * inp * read / 1e6
            + self.cache_write_tokens * inp * CACHE_WRITE_MULTIPLIER / 1e6
            + self.output_tokens * out / 1e6
            + self.web_searches * WEB_SEARCH_PRICE_PER_1K / 1000
            + self.extra_cost_usd
        )

    @property
    def total_input_tokens(self) -> int:
        return self.input_tokens + self.cache_read_tokens + self.cache_write_tokens

    @property
    def cache_hit_rate(self) -> float:
        """Share of input tokens read from the prompt cache."""
        total = self.total_input_tokens
        return self.cache_read_tokens / total if total else 0.0

    def to_dict(self, model: str) -> dict:
        return {
            "input_tokens": self.input_tokens,
            "cache_read_tokens": self.cache_read_tokens,
            "cache_write_tokens": self.cache_write_tokens,
            "output_tokens": self.output_tokens,
            "web_searches": self.web_searches,
            "web_fetches": self.web_fetches,
            "seconds": round(self.seconds, 1),
            "extra_cost_usd": round(self.extra_cost_usd, 4),
            "cache_hit_rate": round(self.cache_hit_rate, 3),
            "estimated_cost_usd": round(self.cost(model), 2),
        }

    @classmethod
    def from_dict(cls, d: dict) -> Usage:
        return cls(
            input_tokens=d.get("input_tokens", 0),
            output_tokens=d.get("output_tokens", 0),
            cache_read_tokens=d.get("cache_read_tokens", 0),
            cache_write_tokens=d.get("cache_write_tokens", 0),
            web_searches=d.get("web_searches", 0),
            web_fetches=d.get("web_fetches", 0),
            seconds=d.get("seconds", 0.0),
            extra_cost_usd=d.get("extra_cost_usd", 0.0),
        )


@dataclass
class StageResult:
    text: str
    sources: list[dict[str, str]] = field(default_factory=list)
    usage: Usage = field(default_factory=Usage)
    data: Any = None  # parsed JSON for structured stages
    summary: str | None = None  # condensed hand-off brief for downstream stages


class LLM:
    """Runs one research stage against Claude."""

    def __init__(
        self,
        model: str = DEFAULT_MODEL,
        effort: str = "high",
        use_fallbacks: bool = True,
        fast: bool = False,
        client: anthropic.Anthropic | None = None,
        summary_model: str = DEFAULT_SUMMARY_MODEL,
    ) -> None:
        if fast and model not in FAST_MODELS:
            raise ValueError(f"Fast mode is only available on: {', '.join(FAST_MODELS)}")
        self.fast = fast
        self.model = model
        self.effort = effort
        self.use_fallbacks = use_fallbacks
        self.summary_model = summary_model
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
        search: bool = True,
        max_fetches: int | None = None,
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
            fetch = {
                "type": "web_fetch_20260318",
                "name": "web_fetch",
                "max_uses": max_fetches if max_fetches is not None else max(2, max_searches // 2),
            }
            params["tools"] = [fetch]
            if search:
                params["tools"].insert(
                    0, {"type": "web_search_20260318", "name": "web_search", "max_uses": max_searches}
                )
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

    def summarize(self, system: str, prompt: str, max_tokens: int = 4000) -> tuple[str, Usage]:
        """One short request on the summary model, with no tools.

        The returned usage carries only its dollar cost (``extra_cost_usd``) and time, so it can be
        added to a stage's usage without being priced at the main model's rates."""
        params: dict[str, Any] = {
            "model": self.summary_model,
            "max_tokens": max_tokens,
            "system": system,
            "output_config": {"effort": "low"},
            "messages": [{"role": "user", "content": prompt}],
        }
        started = time.monotonic()
        with self.client.beta.messages.stream(**params) as stream:
            msg = stream.get_final_message()
        raw = Usage()
        _accumulate_usage(raw, msg)
        usage = Usage(extra_cost_usd=raw.cost(self.summary_model), seconds=time.monotonic() - started)
        text = "\n".join(b.text for b in msg.content if getattr(b, "type", None) == "text").strip()
        return text, usage


def _accumulate_usage(usage: Usage, msg: Any) -> None:
    u = getattr(msg, "usage", None)
    if u is None:
        return
    usage.input_tokens += getattr(u, "input_tokens", 0) or 0
    usage.cache_write_tokens += getattr(u, "cache_creation_input_tokens", 0) or 0
    usage.cache_read_tokens += getattr(u, "cache_read_input_tokens", 0) or 0
    usage.output_tokens += getattr(u, "output_tokens", 0) or 0
    stu = getattr(u, "server_tool_use", None)
    if stu is not None:
        usage.web_searches += getattr(stu, "web_search_requests", 0) or 0
        usage.web_fetches += getattr(stu, "web_fetch_requests", 0) or 0
