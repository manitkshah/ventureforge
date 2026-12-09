"""Runs the research stages in dependency order, in parallel where possible."""

from __future__ import annotations

import json
from collections.abc import Callable
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from dataclasses import dataclass, field

from .llm import LLM, StageResult, Usage, is_fatal
from .stages import SCORE_WEIGHTS, STAGES, SYSTEM_PROMPT, VERDICT_SCHEMA, Stage

DEPTHS: dict[str, dict] = {
    # searches per stage (before each stage's weight) and Claude's effort level
    "quick": {"searches": 4, "effort": "medium"},
    "standard": {"searches": 8, "effort": "high"},
    "deep": {"searches": 15, "effort": "xhigh"},
}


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


def build_prompt(stage: Stage, idea: str, context: str, results: dict[str, StageResult]) -> str:
    parts = [f"<business_idea>\n{idea.strip()}\n</business_idea>"]
    if context.strip():
        parts.append(f"<founder_context>\n{context.strip()}\n</founder_context>")
    for dep in stage.deps:
        r = results.get(dep)
        if r is None:
            continue
        body = json.dumps(r.data, indent=2) if r.data is not None else r.text
        parts.append(f'<prior_research stage="{dep}">\n{body}\n</prior_research>')
    parts.append(f"<task>\n{stage.instructions}\n</task>")
    return "\n\n".join(parts)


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
) -> ResearchRun:
    """Run the pipeline and return what finished.

    Stages already in ``existing`` (from an earlier run) are reused. Once the estimated spend
    reaches ``max_cost``, or an account/billing error occurs, no new stages are started;
    stages already running finish, and the run can be completed later with ``existing``.
    """
    if depth not in DEPTHS:
        raise ValueError(f"depth must be one of {sorted(DEPTHS)}")
    cfg = DEPTHS[depth]
    run = ResearchRun(idea=idea, context=context, depth=depth, model=llm.model)
    run.results.update(existing or {})
    if prior_usage is not None:
        run.prior_usage = prior_usage
    pending = [s for s in stages if s.key not in run.results]
    failed: set[str] = set()

    def execute(stage: Stage) -> StageResult:
        return llm.run(
            SYSTEM_PROMPT,
            build_prompt(stage, idea, context, run.results),
            web=stage.web,
            max_searches=max(1, round(cfg["searches"] * stage.search_weight)),
            json_schema=VERDICT_SCHEMA if stage.structured else None,
            on_event=(lambda msg, s=stage: on_event(s, msg)) if on_event else None,
        )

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
    if stop_reason:
        run.stopped = stop_reason
        for stage in pending:
            run.errors.setdefault(stage.key, f"not run: {stop_reason}")
    return run
