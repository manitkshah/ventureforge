"""Ideation mode: scan a space for opportunities, then generate and pre-screen ideas."""

from __future__ import annotations

from dataclasses import dataclass

from .llm import LLM, Usage
from .stages import SYSTEM_PROMPT

SCAN_TASK = """## Opportunity Scan
Research this space as it stands today and map where the opportunities are:
- Fast-growing niches and segments, with numbers.
- Recent shifts creating openings (technology, regulation, cost curves, behavior).
- Recurring, unsolved customer complaints (forums, reviews, communities), with quotes and links.
- Crowded areas to avoid, and why.
- Notable recent startups, funding rounds and exits that signal where demand is."""

IDEAS_SCHEMA: dict = {
    "type": "object",
    "additionalProperties": False,
    "required": ["ideas"],
    "properties": {
        "ideas": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": [
                    "name",
                    "pitch",
                    "target_customer",
                    "problem",
                    "business_model",
                    "why_now",
                    "evidence",
                    "biggest_risk",
                    "startup_cost",
                    "attractiveness",
                    "feasibility",
                ],
                "properties": {
                    "name": {"type": "string"},
                    "pitch": {"type": "string"},
                    "target_customer": {"type": "string"},
                    "problem": {"type": "string"},
                    "business_model": {"type": "string"},
                    "why_now": {"type": "string"},
                    "evidence": {"type": "string", "description": "Signals from the scan, with source links"},
                    "biggest_risk": {"type": "string"},
                    "startup_cost": {"type": "string", "enum": ["under_10k", "10k_to_100k", "100k_to_1m", "over_1m"]},
                    "attractiveness": {"type": "integer", "description": "1-10: market, demand, margins"},
                    "feasibility": {"type": "integer", "description": "1-10: for this founder, given context"},
                },
            },
        }
    },
}


@dataclass
class IdeationResult:
    scan: str
    ideas: list[dict]
    sources: list[dict]
    usage: Usage


def ideate(theme: str, *, count: int, context: str, llm: LLM, searches: int = 10, on_event=None) -> IdeationResult:
    base = f"<space_to_explore>\n{theme.strip()}\n</space_to_explore>"
    if context.strip():
        base += f"\n\n<founder_context>\n{context.strip()}\n</founder_context>"

    scan = llm.run(SYSTEM_PROMPT, f"{base}\n\n<task>\n{SCAN_TASK}\n</task>", max_searches=searches, on_event=on_event)
    ideas_task = (
        f"Using the opportunity scan, propose exactly {count} distinct, specific business ideas in this "
        "space that a founder with the given context could realistically start. Favor ideas with evidence "
        "of real demand and a clear path to profit; avoid generic or crowded concepts. Be honest in the "
        "scores (1-10) and put the strongest ideas first."
    )
    structured = llm.run(
        SYSTEM_PROMPT,
        f'{base}\n\n<prior_research stage="scan">\n{scan.text}\n</prior_research>\n\n<task>\n{ideas_task}\n</task>',
        web=False,
        json_schema=IDEAS_SCHEMA,
    )
    usage = Usage()
    usage.add(scan.usage)
    usage.add(structured.usage)
    ideas = sorted(
        structured.data["ideas"],
        key=lambda i: i["attractiveness"] + i["feasibility"],
        reverse=True,
    )
    return IdeationResult(scan=scan.text, ideas=ideas, sources=scan.sources, usage=usage)


def ideas_markdown(theme: str, result: IdeationResult) -> str:
    out = [f"# VentureForge Ideas: {theme.strip()[:100]}", "", "## Shortlist", ""]
    out += ["| # | Idea | Attractiveness | Feasibility | Startup cost |", "|---|---|---|---|---|"]
    for n, i in enumerate(result.ideas, 1):
        out.append(
            f"| {n} | **{i['name']}** | {i['attractiveness']}/10 | {i['feasibility']}/10 | {i['startup_cost']} |"
        )
    out.append("")
    for n, i in enumerate(result.ideas, 1):
        out += [
            f"### {n}. {i['name']}",
            f"{i['pitch']}",
            "",
            f"- **Customer:** {i['target_customer']}",
            f"- **Problem:** {i['problem']}",
            f"- **Model:** {i['business_model']}",
            f"- **Why now:** {i['why_now']}",
            f"- **Evidence:** {i['evidence']}",
            f"- **Biggest risk:** {i['biggest_risk']}",
            "",
        ]
    out += [result.scan, ""]
    if result.sources:
        out += ["## Sources consulted", ""]
        out += [f"{k}. [{s['title']}]({s['url']})" for k, s in enumerate(result.sources, 1)]
    return "\n".join(out)
