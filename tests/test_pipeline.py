"""Offline tests: a fake Anthropic client stands in for the API."""

from __future__ import annotations

import json
import threading
from types import SimpleNamespace as NS

import pytest

from ventureforge.ideate import ideate
from ventureforge.llm import LLM, StageRefused
from ventureforge.pipeline import run_research, weighted_score
from ventureforge.report import build_report, github_anchor, load_run, save_run
from ventureforge.stages import SCORE_WEIGHTS, STAGE_BY_KEY, STAGES


def usage(searches=0):
    return NS(
        input_tokens=1000,
        output_tokens=500,
        cache_creation_input_tokens=0,
        cache_read_input_tokens=0,
        server_tool_use=NS(web_search_requests=searches, web_fetch_requests=0),
    )


def text(t, url=None):
    cits = [NS(url=url, title="Cited " + url)] if url else None
    return NS(type="text", text=t, citations=cits)


def msg(content, stop="end_turn", searches=0):
    return NS(content=content, stop_reason=stop, usage=usage(searches), container=None, stop_details=None)


VERDICT = {
    "verdict": "GO_WITH_CONDITIONS",
    "confidence": "medium",
    "one_line_summary": "Real demand, thin margins until scale.",
    "scores": [{"dimension": d, "score": 7, "rationale": "ok"} for d in SCORE_WEIGHTS],
    "key_strengths": ["Clear pain"],
    "key_risks": ["CAC"],
    "kill_criteria": ["<5% landing page conversion"],
    "assumptions_to_validate": [
        {"assumption": "SMBs pay $50/mo", "cheapest_test": "pre-sales", "success_threshold": "10 paid"}
    ],
    "profitability": {
        "revenue_model": "SaaS",
        "gross_margin_estimate": "80%",
        "ltv_to_cac_estimate": "3:1",
        "months_to_break_even_estimate": "18",
        "startup_capital_needed_usd": "$40k",
    },
}


class FakeStream:
    def __init__(self, message):
        self.message = message

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def get_final_message(self):
        return self.message


class FakeClient:
    """Answers each request based on the <task> in the prompt."""

    def __init__(self, fail_stage=None, fail_exc=None):
        self.fail_exc = fail_exc
        self.calls = []
        self.lock = threading.Lock()
        self.fail_stage = fail_stage
        self.beta = NS(messages=NS(stream=self.stream))

    def stream(self, **params):
        with self.lock:
            self.calls.append(params)
        prompt = params["messages"][0]["content"]
        if "format" in params["output_config"]:
            schema = params["output_config"]["format"]["schema"]
            if "ideas" in schema["properties"]:
                idea = {k: "x" for k in schema["properties"]["ideas"]["items"]["required"]}
                idea.update(startup_cost="under_10k", attractiveness=6, feasibility=8)
                weak = dict(idea, name="weak", attractiveness=2, feasibility=2)
                return FakeStream(msg([text(json.dumps({"ideas": [weak, dict(idea, name="strong")]}))]))
            return FakeStream(msg([text(json.dumps(VERDICT))]))
        task = prompt.split("<task>")[1]
        heading = task.strip().splitlines()[0]
        if self.fail_stage and self.fail_stage in heading:
            raise self.fail_exc or RuntimeError("boom")
        search_result = NS(
            type="web_search_tool_result",
            content=[NS(url="https://example.com/a", title="Example A")],
        )
        return FakeStream(msg([search_result, text(f"{heading}\n\nBody.", url="https://example.com/b")], searches=2))


def test_full_pipeline_runs_in_dependency_order(tmp_path):
    client = FakeClient()
    llm = LLM(client=client)
    order = []
    run = run_research("An app for X", context="solo founder", llm=llm, on_start=lambda s: order.append(s.key))

    assert set(run.results) == {s.key for s in STAGES}
    assert not run.errors
    for stage in STAGES:
        for dep in stage.deps:
            assert order.index(dep) < order.index(stage.key)
    assert run.overall_score == 70
    assert run.usage.web_searches == 2 * sum(1 for s in STAGES if s.web)

    # Request shape: web tools on research stages, none on the verdict; fallbacks on.
    stage_calls = [c for c in client.calls if c["model"] == "claude-opus-5-5"]
    assert len(stage_calls) == len(STAGES)
    for call in stage_calls:
        assert call["fallbacks"] == "default"
        assert call["thinking"] == {"type": "adaptive"}
        if "format" in call["output_config"]:
            assert "tools" not in call
        else:
            assert [t["type"] for t in call["tools"]] == ["web_search_20260318", "web_fetch_20260318"]

    # Later stages receive earlier research.
    plan_prompt = next(c for c in client.calls if "## Implementation Plan" in c["messages"][0]["content"])
    assert '<prior_research stage="strategy"' in plan_prompt["messages"][0]["content"]
    assert "solo founder" in plan_prompt["messages"][0]["content"]

    folder = save_run(run, tmp_path)
    report = (folder / "report.md").read_text()
    assert "GO, with conditions" in report and "70/100" in report
    assert "https://example.com/a" in report and "https://example.com/b" in report
    assert json.loads((folder / "scorecard.json").read_text())["overall_score"] == 70
    assert len(list((folder / "stages").glob("*.sources.json"))) == len(STAGES)
    assert all(c.get("cache_control") == {"type": "ephemeral"} for c in stage_calls)


def test_failed_stage_skips_dependents():
    run = run_research("idea", llm=LLM(client=FakeClient(fail_stage="Competitive Landscape")))
    assert "competitors" in run.errors
    for key in ("economics", "risks", "verdict", "strategy", "plan"):
        assert key in run.errors and key not in run.results
    assert "customers" in run.results
    assert "Incomplete stages" in build_report(run)


def test_pause_turn_is_resumed():
    client = FakeClient()
    replies = iter([msg([text("part one")], stop="pause_turn"), msg([text("part two")])])
    client.beta.messages.stream = lambda **p: (client.calls.append(p), FakeStream(next(replies)))[1]
    result = LLM(client=client).run("sys", "prompt")
    assert result.text == "part one\npart two"
    assert len(client.calls) == 2
    assert client.calls[1]["messages"][-1]["role"] == "assistant"


def test_refusal_raises():
    client = FakeClient()
    refused = msg([], stop="refusal")
    refused.stop_details = NS(category="other", explanation="declined")
    client.beta.messages.stream = lambda **p: FakeStream(refused)
    with pytest.raises(StageRefused):
        LLM(client=client).run("sys", "prompt")


def test_search_error_result_is_ignored():
    client = FakeClient()
    err = NS(type="web_search_tool_result", content=NS(error_code="max_uses_exceeded"))
    client.beta.messages.stream = lambda **p: FakeStream(msg([err, text("done")]))
    result = LLM(client=client).run("sys", "prompt")
    assert result.text == "done" and result.sources == []


def test_ideate_sorts_by_score():
    result = ideate("pet care", count=2, context="", llm=LLM(client=FakeClient()))
    assert [i["name"] for i in result.ideas] == ["strong", "weak"]


def test_weighted_score_bounds():
    assert weighted_score([{"dimension": d, "score": 10} for d in SCORE_WEIGHTS]) == 100
    assert weighted_score([{"dimension": d, "score": 1} for d in SCORE_WEIGHTS]) == 10
    assert abs(sum(SCORE_WEIGHTS.values()) - 1.0) < 1e-9


def test_anchor_matches_github():
    assert github_anchor(STAGE_BY_KEY["customers"].title) == "customer--demand-signals"


def _billing_error():
    import anthropic
    import httpx2

    req = httpx2.Request("POST", "https://api.anthropic.com/v1/messages")
    resp = httpx2.Response(400, request=req)
    return anthropic.BadRequestError(
        "Your credit balance is too low to access the Anthropic API.", response=resp, body=None
    )


def test_billing_error_stops_run_and_resume_finishes_it(tmp_path):
    client = FakeClient(fail_stage="Market Analysis", fail_exc=_billing_error())
    run = run_research("idea", context="ctx", llm=LLM(client=client), max_parallel=1)
    assert "market" in run.errors and "verdict" in run.errors
    assert "framing" in run.results
    folder = save_run(run, tmp_path)

    card, existing = load_run(folder)
    assert card["idea"] == "idea" and card["context"] == "ctx"
    assert "framing" in existing and "market" not in existing
    assert existing["framing"].sources  # sources survive the round trip

    client2 = FakeClient()
    run2 = run_research(card["idea"], context=card["context"], llm=LLM(client=client2), existing=existing)
    assert not run2.errors and set(run2.results) == {s.key for s in STAGES}
    reran = {c["messages"][0]["content"].split("<task>")[1].strip().splitlines()[0] for c in client2.calls}
    assert "## Idea Framing" not in reran
    save_run(run2, tmp_path, folder)
    assert "70/100" in (folder / "report.md").read_text()


def test_budget_cap_stops_new_stages_and_is_resumable(tmp_path):
    run = run_research("idea", llm=LLM(client=FakeClient()), max_cost=0.01)
    assert set(run.results) == {"framing"}
    assert run.stopped and "max-cost" in run.stopped
    assert run.errors["verdict"].startswith("not run")
    folder = save_run(run, tmp_path)
    _, existing = load_run(folder)
    run2 = run_research("idea", llm=LLM(client=FakeClient()), existing=existing)
    assert not run2.errors


def test_fast_mode_sets_speed_and_doubles_cost_estimate():
    client = FakeClient()
    result = LLM(client=client, fast=True).run("sys", "<task>\n## X\n</task>")
    assert client.calls[0]["speed"] == "fast"
    normal = LLM(client=FakeClient()).run("sys", "<task>\n## X\n</task>")
    assert result.usage.cost("claude-opus-5-5") > normal.usage.cost("claude-opus-5-5")
    with pytest.raises(ValueError):
        LLM(client=client, model="claude-haiku-5-5", fast=True)


def test_report_lists_inline_citations_when_sources_missing(tmp_path):
    from ventureforge.llm import StageResult
    from ventureforge.pipeline import ResearchRun

    run = ResearchRun(idea="i", context="", depth="standard", model="claude-opus-5-5")
    run.results["market"] = StageResult(text="## Market Analysis\nGrew 14% ([Report](https://ex.com/r)).")
    report = build_report(run)
    assert "## Sources consulted" in report and "[Report](https://ex.com/r)" in report.split("## Sources consulted")[1]


def test_resume_reports_total_usage_and_budget_is_per_session(tmp_path):
    from ventureforge.report import prior_usage

    first = run_research("idea", llm=LLM(client=FakeClient()), max_cost=0.01)
    folder = save_run(first, tmp_path)
    card, existing = load_run(folder)
    prior = prior_usage(card)
    assert prior.input_tokens == first.usage.input_tokens > 0
    second = run_research("idea", llm=LLM(client=FakeClient()), existing=existing, prior_usage=prior, max_cost=100)
    assert not second.errors
    assert second.usage.input_tokens > prior.input_tokens


def _prompt_for(client, heading):
    return next(
        c["messages"][0]["content"] for c in client.calls if f"<task>\n{heading}" in c["messages"][0]["content"]
    )


def test_condensed_handoff_sends_briefs_to_web_stages_and_full_text_to_verdict(tmp_path):
    client = FakeClient()
    run = run_research("idea", llm=LLM(client=client))
    brief_calls = [c for c in client.calls if c["model"] == "claude-sonnet-5-5"]
    # Every markdown stage that a later web stage reads gets one brief; the verdict JSON and the plan don't.
    assert len(brief_calls) == 7
    assert all("tools" not in c for c in brief_calls)

    plan = _prompt_for(client, "## Implementation Plan")
    assert '<prior_research stage="strategy" form="brief">' in plan
    assert '<prior_research stage="verdict">' in plan  # structured verdict always passed in full
    verdict = _prompt_for(client, "Act as the investment committee")
    assert 'form="brief"' not in verdict and '<prior_research stage="risks">' in verdict

    # Brief spend is counted, and briefs survive save and resume.
    assert run.results["framing"].usage.extra_cost_usd > 0
    folder = save_run(run, tmp_path)
    card, existing = load_run(folder)
    assert existing["framing"].summary
    assert card["handoff"] == "condensed" and set(card["stage_usage"]) == {s.key for s in STAGES}
    assert card["wall_seconds"] >= 0


def test_full_handoff_writes_no_briefs():
    client = FakeClient()
    run = run_research("idea", llm=LLM(client=client), handoff="full")
    assert not run.errors
    assert all(c["model"] == "claude-opus-5-5" for c in client.calls)
    assert 'form="brief"' not in _prompt_for(client, "## Implementation Plan")


def test_failed_brief_falls_back_to_full_text():
    client = FakeClient()
    original = client.beta.messages.stream

    def stream(**params):
        if params["model"] == "claude-sonnet-5-5":
            raise RuntimeError("summary model unavailable")
        return original(**params)

    client.beta.messages.stream = stream
    run = run_research("idea", llm=LLM(client=client))
    assert not run.errors
    assert 'form="brief"' not in _prompt_for(client, "## Implementation Plan")


def test_cost_counts_cache_reads_and_writes_at_their_own_rates():
    from ventureforge.llm import Usage

    u = Usage(input_tokens=1_000_000)
    assert round(u.cost("claude-opus-5-5"), 2) == 4.00
    assert round(Usage(cache_read_tokens=1_000_000).cost("claude-opus-5-5"), 2) == 0.20
    assert round(Usage(cache_write_tokens=1_000_000).cost("claude-opus-5-5"), 2) == 5.00
    assert round(Usage(cache_read_tokens=1_000_000).cost("claude-sonnet-5-5"), 2) == 0.20
    assert Usage(cache_read_tokens=3, input_tokens=1).cache_hit_rate == 0.75
