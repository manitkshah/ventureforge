"""Runs the research stages in dependency order, in parallel where possible."""

from __future__ import annotations

import json
import time
from collections.abc import Callable
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from dataclasses import dataclass, field

from .llm import LLM, StageResult, Usage, is_fatal
from .stages import BRIEF_SYSTEM_PROMPT, BRIEF_TASK, SCORE_WEIGHTS, STAGES, SYSTEM_PROMPT, VERDICT_SCHEMA, Stage

DEPTHS: dict[str, dict] = {
    # searches per stage (before each stage's weight) and Claude's effort level
    "quick": {"searches": 4, "effort": "medium"},
    "standard": {"searches": 8, "effort": "high"},
    "deep": {"searches": 15, "effort": "xhigh"},
}

# How earlier research reaches later stages:
# - "condensed": stages that search the web get a short brief of each earlier stage. Every search
#   iteration re-reads the whole prompt, so a smaller prompt saves on every iteration. Stages without
#   web access (the verdict) and structured results (the verdict JSON) are always passed in full.
# - "full": every stage gets the full text of the stages it depends on (the v0.2 behavior).
HANDOFFS = ("condensed", "full")


@dataclass
class ResearchRun:
    idea: str
    context: str
    depth: str
    model: str
    results: dict[str, StageResult] = field(default_factory=dict)
    errors: dict[str, str] = field(default_factory=dict)
    stopped: str | None = None  # why the run stopped early, if it did
    prior_usage: Usage = field(default_factory=Usage)  # spend from earlier sessions of a resumed run
    handoff: str = "condensed"
    # Per-stage usage, as saved in scorecard.json; reused stages keep their numbers from earlier sessions.
    stage_usage: dict[str, dict] = field(default_factory=dict)
    wall_seconds: float = 0.0  # elapsed time across all sessions of the run

    @property
    def usage(self) -> Usage:
        """Total usage across this session and any earlier sessions of a resumed run."""
        total = Usage()
        total.add(self.prior_usage)
        for r in self.results.values():
            total.add(r.usage)
        return total

    @property
    def verdict(self) -> dict | None:
        r = self.results.get("verdict")
        return r.data if r else None

    @property
    def overall_score(self) -> int | None:
        v = self.verdict
        return weighted_score(v["scores"]) if v else None


def weighted_score(scores: list[dict]) -> int:
    """Weighted 0-100 score from 1-10 dimension scores (missing dimensions are ignored)."""
    got = {s["dimension"]: max(1, min(10, int(s["score"]))) for s in scores}
    weights = {d: w for d, w in SCORE_WEIGHTS.items() if d in got}
    if not weights:
        return 0
    total_w = sum(weights.values())
    return round(sum(got[d] * w for d, w in weights.items()) / total_w * 10)


def build_prompt(stage: Stage, idea: str, context: str, results: dict[str, StageResult], handoff: str = "full") -> str:
    parts = [f"<business_idea>\n{idea.strip()}\n</business_idea>"]
    if context.strip():
        parts.append(f"<founder_context>\n{context.strip()}\n</founder_context>")
    for dep in stage.deps:
        r = results.get(dep)
        if r is None:
            continue
        if r.data is not None:
            parts.append(f'<prior_research stage="{dep}">\n{json.dumps(r.data, indent=2)}\n</prior_research>')
        elif handoff == "condensed" and stage.web and r.summary:
            parts.append(f'<prior_research stage="{dep}" form="brief">\n{r.summary}\n</prior_research>')
        else:
            parts.append(f'<prior_research stage="{dep}">\n{r.text}\n</prior_research>')
    parts.append(f"<task>\n{stage.instructions}\n</task>")
    return "\n\n".join(parts)


def needs_brief(stage: Stage, stages: tuple[Stage, ...]) -> bool:
    """A brief is worth writing when a later web-searching stage depends on this stage's text."""
    return not stage.structured and any(stage.key in s.deps and s.web for s in stages)


def write_brief(llm: LLM, stage: Stage, result: StageResult) -> None:
    """Attach a short hand-off brief to ``result``. On failure, later stages get the full text."""
    try:
        prompt = f'<research stage="{stage.key}">\n{result.text}\n</research>\n\n<task>\n{BRIEF_TASK}\n</task>'
        brief, usage = llm.summarize(BRIEF_SYSTEM_PROMPT, prompt)
    except Exception as exc:
        if is_fatal(exc):
            raise
        return
    if brief:
        result.summary = brief
        result.usage.add(usage)


def run_research(
    idea: str,
    *,
    context: str = "",
    depth: str = "standard",
    llm: LLM,
    stages: tuple[Stage, ...] = STAGES,
    max_parallel: int = 4,
    on_start: Callable[[Stage], None] | None = None,
    on_done: Callable[[Stage, StageResult], None] | None = None,
    on_error: Callable[[Stage, Exception], None] | None = None,
    on_event: Callable[[Stage, str], None] | None = None,
    existing: dict[str, StageResult] | None = None,
    max_cost: float | None = None,
    prior_usage: Usage | None = None,
    handoff: str = "condensed",
    stage_usage: dict[str, dict] | None = None,
    prior_wall_seconds: float = 0.0,
) -> ResearchRun:
    """Run the pipeline and return what finished.

    Stages already in ``existing`` (from an earlier run) are reused. Once the estimated spend
    reaches ``max_cost``, or an account/billing error occurs, no new stages are started;
    stages already running finish, and the run can be completed later with ``existing``.
    """
    if depth not in DEPTHS:
        raise ValueError(f"depth must be one of {sorted(DEPTHS)}")
    if handoff not in HANDOFFS:
        raise ValueError(f"handoff must be one of {HANDOFFS}")
    cfg = DEPTHS[depth]
    run = ResearchRun(idea=idea, context=context, depth=depth, model=llm.model, handoff=handoff)
    run.stage_usage.update(stage_usage or {})
    started = time.monotonic()
    run.results.update(existing or {})
    if prior_usage is not None:
        run.prior_usage = prior_usage
    pending = [s for s in stages if s.key not in run.results]
    failed: set[str] = set()

    def execute(stage: Stage) -> StageResult:
        result = llm.run(
            SYSTEM_PROMPT,
            build_prompt(stage, idea, context, run.results, handoff),
            web=stage.web,
            max_searches=max(1, round(cfg["searches"] * stage.search_weight)),
            json_schema=VERDICT_SCHEMA if stage.structured else None,
            on_event=(lambda msg, s=stage: on_event(s, msg)) if on_event else None,
        )
        if handoff == "condensed" and needs_brief(stage, stages):
            write_brief(llm, stage, result)
        return result

    stop_reason: str | None = None
    pool = ThreadPoolExecutor(max_workers=max_parallel)
    running: dict[Future, Stage] = {}
    try:
        while pending or running:
            # Skip stages whose dependencies failed.
            for stage in list(pending):
                if any(d in failed for d in stage.deps):
                    pending.remove(stage)
                    failed.add(stage.key)
                    run.errors[stage.key] = "skipped: a stage it depends on failed"
            ready = [] if stop_reason else [s for s in pending if all(d in run.results for d in s.deps)]
            for stage in ready:
                pending.remove(stage)
                if on_start:
                    on_start(stage)
                running[pool.submit(execute, stage)] = stage
            if not running:
                break
            done, _ = wait(running, return_when=FIRST_COMPLETED)
            for fut in done:
                stage = running.pop(fut)
                try:
                    result = fut.result()
                except Exception as exc:  # keep going; report the failure at the end
                    failed.add(stage.key)
                    run.errors[stage.key] = f"{type(exc).__name__}: {exc}"
                    if on_error:
                        on_error(stage, exc)
                    if is_fatal(exc):
                        stop_reason = "the run stopped after an account or billing error"
                    continue
                run.results[stage.key] = result
                run.stage_usage[stage.key] = result.usage.to_dict(llm.model)
                if on_done:
                    on_done(stage, result)
                session_cost = run.usage.cost(llm.model) - run.prior_usage.cost(llm.model)
                if max_cost is not None and not stop_reason and session_cost >= max_cost:
                    stop_reason = f"the run reached its --max-cost budget of ${max_cost:.2f}"
    except KeyboardInterrupt:
        stop_reason = "the run was interrupted"
        for stage in running.values():
            run.errors[stage.key] = f"not finished: {stop_reason}"
        running.clear()
        pool.shutdown(wait=False, cancel_futures=True)
    else:
        pool.shutdown(wait=True)
    run.wall_seconds = prior_wall_seconds + (time.monotonic() - started)
    if stop_reason:
        run.stopped = stop_reason
        for stage in pending:
            run.errors.setdefault(stage.key, f"not run: {stop_reason}")
    return run
