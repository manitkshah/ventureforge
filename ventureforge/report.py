"""Turns a ResearchRun into a Markdown report plus machine-readable files."""

from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

from .llm import StageResult, Usage
from .pipeline import ResearchRun
from .stages import SCORE_WEIGHTS, STAGES

INLINE_LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")

VERDICT_LABEL = {
    "GO": "GO",
    "GO_WITH_CONDITIONS": "GO, with conditions",
    "PIVOT": "PIVOT",
    "NO_GO": "NO-GO",
}


def slugify(text: str, max_len: int = 50) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:max_len].rstrip("-") or "idea"


def github_anchor(heading: str) -> str:
    """Anchor GitHub generates for a Markdown heading."""
    return re.sub(r"[^a-z0-9 _-]", "", heading.lower()).replace(" ", "-")


def _title(dim: str) -> str:
    return dim.replace("_", " ").capitalize()


def verdict_markdown(run: ResearchRun) -> str:
    v = run.verdict
    if not v:
        return "## Viability Verdict\n\n_The verdict stage did not complete._\n"
    lines = [
        "## Viability Verdict",
        "",
        f"**Verdict: {VERDICT_LABEL.get(v['verdict'], v['verdict'])}** · "
        f"**Score: {run.overall_score}/100** · Confidence: {v['confidence']}",
        "",
        f"> {v['one_line_summary']}",
        "",
        "| Dimension | Score (1-10) | Weight | Rationale |",
        "|---|---|---|---|",
    ]
    for s in v["scores"]:
        w = SCORE_WEIGHTS.get(s["dimension"], 0)
        rationale = s["rationale"].replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {_title(s['dimension'])} | {s['score']} | {w:.0%} | {rationale} |")
    p = v["profitability"]
    lines += [
        "",
        "### Profitability snapshot",
        f"- **Revenue model:** {p['revenue_model']}",
        f"- **Gross margin:** {p['gross_margin_estimate']}",
        f"- **LTV:CAC:** {p['ltv_to_cac_estimate']}",
        f"- **Break-even:** {p['months_to_break_even_estimate']}",
        f"- **Capital to start:** {p['startup_capital_needed_usd']}",
        "",
        "### Key strengths",
        *[f"- {x}" for x in v["key_strengths"]],
        "",
        "### Key risks",
        *[f"- {x}" for x in v["key_risks"]],
        "",
        "### Kill criteria (stop or pivot if...)",
        *[f"- {x}" for x in v["kill_criteria"]],
        "",
        "### Assumptions to validate first",
        "| Assumption | Cheapest test | Success threshold |",
        "|---|---|---|",
        *[
            f"| {a['assumption']} | {a['cheapest_test']} | {a['success_threshold']} |"
            for a in v["assumptions_to_validate"]
        ],
        "",
    ]
    return "\n".join(lines)


def build_report(run: ResearchRun) -> str:
    usage = run.usage
    out = [
        f"# VentureForge Report: {run.idea.strip().splitlines()[0][:100]}",
        "",
        f"_Generated {date.today().isoformat()} · model `{run.model}` · depth `{run.depth}` · "
        f"{usage.web_searches} web searches · est. cost ${usage.cost(run.model):.2f}_",
        "",
        "> AI-generated research. Figures marked as estimates are assumptions, and sources "
        "should be checked before you commit money.",
        "",
        "## The idea",
        "",
        run.idea.strip(),
        "",
    ]
    if run.context.strip():
        out += ["**Founder context:** " + run.context.strip(), ""]

    out += ["## Contents", ""]
    for s in STAGES:
        if s.key in run.results:
            out.append(f"- [{s.title}](#{github_anchor(s.title)})")
    out.append("")

    # Verdict first: it's what the reader wants, then the evidence behind it.
    out.append(verdict_markdown(run))
    for s in STAGES:
        if s.key == "verdict" or s.key not in run.results:
            continue
        text = run.results[s.key].text
        if not text.lstrip().startswith("## "):
            text = f"## {s.title}\n\n{text}"
        out += [text, ""]

    if run.errors:
        out += ["## Incomplete stages", ""]
        out += [f"- **{k}**: {v}" for k, v in run.errors.items()]
        out.append("")

    sources: dict[str, str] = {}
    for r in run.results.values():
        for src in r.sources:
            sources.setdefault(src["url"], src["title"])
        # Inline citations count too (and are all we have for runs saved before v0.2).
        for title, url in INLINE_LINK.findall(r.text):
            sources.setdefault(url, title)
    if sources:
        out += ["## Sources consulted", ""]
        out += [f"{i}. [{t}]({u})" for i, (u, t) in enumerate(sources.items(), 1)]
        out.append("")
    return "\n".join(out)


def save_run(run: ResearchRun, out_dir: Path, folder: Path | None = None) -> Path:
    """Write the run to a new folder under ``out_dir``, or into ``folder`` when resuming."""
    if folder is None:
        folder = out_dir / f"{date.today().isoformat()}-{slugify(run.idea)}"
        n = 2
        while folder.exists():
            folder = out_dir / f"{date.today().isoformat()}-{slugify(run.idea)}-{n}"
            n += 1
    (folder / "stages").mkdir(parents=True, exist_ok=True)
    (folder / "report.md").write_text(build_report(run), encoding="utf-8")
    for i, s in enumerate(STAGES, 1):
        r = run.results.get(s.key)
        if r is not None:
            body = json.dumps(r.data, indent=2) if r.data is not None else r.text
            ext = "json" if r.data is not None else "md"
            (folder / "stages" / f"{i:02d}-{s.key}.{ext}").write_text(body, encoding="utf-8")
            (folder / "stages" / f"{i:02d}-{s.key}.sources.json").write_text(
                json.dumps(r.sources, indent=2), encoding="utf-8"
            )
            if r.summary:
                (folder / "stages" / f"{i:02d}-{s.key}.brief.md").write_text(r.summary, encoding="utf-8")
    usage = run.usage
    summary = {
        "idea": run.idea,
        "context": run.context,
        "model": run.model,
        "depth": run.depth,
        "overall_score": run.overall_score,
        "verdict": run.verdict,
        "handoff": run.handoff,
        "wall_seconds": round(run.wall_seconds, 1),
        "errors": run.errors,
        "usage": usage.to_dict(run.model),
        "stage_usage": {s.key: run.stage_usage[s.key] for s in STAGES if s.key in run.stage_usage},
    }
    (folder / "scorecard.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return folder


def load_run(folder: Path) -> tuple[dict, dict[str, StageResult]]:
    """Read a saved run: its scorecard.json and the stages that completed."""
    card_path = folder / "scorecard.json"
    if not card_path.exists():
        raise FileNotFoundError(f"{card_path} not found; is this a VentureForge report folder?")
    card = json.loads(card_path.read_text(encoding="utf-8"))
    results: dict[str, StageResult] = {}
    for i, s in enumerate(STAGES, 1):
        base = folder / "stages" / f"{i:02d}-{s.key}"
        src_file = base.with_name(base.name + ".sources.json")
        sources = json.loads(src_file.read_text(encoding="utf-8")) if src_file.exists() else []
        brief_file = base.with_name(base.name + ".brief.md")
        summary = brief_file.read_text(encoding="utf-8") if brief_file.exists() else None
        if s.structured and base.with_suffix(".json").exists():
            data = json.loads(base.with_suffix(".json").read_text(encoding="utf-8"))
            results[s.key] = StageResult(text=json.dumps(data), sources=sources, data=data)
        elif not s.structured and base.with_suffix(".md").exists():
            text = base.with_suffix(".md").read_text(encoding="utf-8")
            if text.strip():
                results[s.key] = StageResult(text=text, sources=sources, summary=summary)
    return card, results


def prior_usage(card: dict) -> Usage:
    """Usage recorded in a saved scorecard, so a resumed run reports its total spend."""
    usage = Usage.from_dict(card.get("usage") or {})
    # Scorecards before v0.3 have no extra_cost_usd; keep their recorded total so resumes add up.
    recorded = (card.get("usage") or {}).get("estimated_cost_usd")
    if recorded is not None and card.get("model"):
        usage.extra_cost_usd += max(0.0, recorded - usage.cost(card["model"]))
    return usage
