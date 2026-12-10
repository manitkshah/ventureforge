"""Benchmark runner: research every benchmark idea, check and grade the reports, summarize."""

from __future__ import annotations

import json
import statistics
from collections.abc import Callable
from datetime import date
from importlib import resources
from pathlib import Path

from ..llm import LLM
from ..pipeline import run_research
from ..report import load_run, prior_usage, save_run
from .checks import check_report
from .grader import grade_report

PAIR_MARGIN = 10


def load_cases(path: Path | None = None) -> dict:
    if path is not None:
        return json.loads(path.read_text(encoding="utf-8"))
    return json.loads(resources.files(__package__).joinpath("benchmark.json").read_text(encoding="utf-8"))


def case_folders(out_dir: Path) -> list[Path]:
    return sorted(p.parent for p in out_dir.glob("*/case.json"))


def run_benchmark(
    cases: list[dict],
    *,
    out_dir: Path,
    llm: LLM,
    depth: str = "standard",
    repeat: int = 1,
    max_cost_per_run: float = 25.0,
    max_total_cost: float = 200.0,
    handoff: str = "condensed",
    on_case: Callable[[str, str], None] | None = None,
) -> tuple[list[Path], str | None]:
    """Research each case (``repeat`` times), skipping finished runs and resuming unfinished ones.

    Stops starting new cases once ``max_total_cost`` is reached. Returns the case folders and,
    if it stopped early, why.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    spent = sum(_cost(f) for f in case_folders(out_dir))
    folders: list[Path] = []
    for case in cases:
        for n in range(1, repeat + 1):
            name = case["id"] if n == 1 else f"{case['id']}-r{n}"
            folder = out_dir / name
            if (folder / "case.json").exists():
                card, existing = load_run(folder)
                if not card.get("errors"):
                    folders.append(folder)
                    continue
            else:
                card, existing = {}, {}
            if spent >= max_total_cost:
                return folders, f"the benchmark reached its ${max_total_cost:.0f} total budget"
            if on_case:
                on_case(name, "resuming" if existing else "running")
            run = run_research(
                case["idea"],
                context=case.get("context", ""),
                depth=depth,
                llm=llm,
                existing=existing,
                max_cost=max_cost_per_run,
                prior_usage=prior_usage(card) if card else None,
                handoff=handoff,
                stage_usage=card.get("stage_usage"),
                prior_wall_seconds=float(card.get("wall_seconds") or 0.0),
            )
            (folder / "stages").mkdir(parents=True, exist_ok=True)
            save_run(run, out_dir, folder)
            (folder / "case.json").write_text(json.dumps(dict(case, repeat=n), indent=2), encoding="utf-8")
            spent += run.usage.cost(llm.model) - (prior_usage(card).cost(llm.model) if card else 0)
            folders.append(folder)
    return folders, None


def _cost(folder: Path) -> float:
    try:
        card = json.loads((folder / "scorecard.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        return 0.0
    return float((card.get("usage") or {}).get("estimated_cost_usd") or 0)


def evaluate_folders(
    folders: list[Path], *, grader: LLM | None = None, citations: int = 20, regrade: bool = False
) -> list[dict]:
    """Checks (and, with ``grader``, grades) each case folder; writes checks.json next to each report."""
    rows = []
    for folder in folders:
        case = json.loads((folder / "case.json").read_text(encoding="utf-8"))
        checks = check_report(folder).to_dict()
        (folder / "checks.json").write_text(json.dumps(checks, indent=2), encoding="utf-8")
        grade = None
        if grader is not None and (regrade or not (folder / "grade.json").exists()):
            grade = grade_report(folder, grader, citations=citations).to_dict()
        elif (folder / "grade.json").exists():
            grade = json.loads((folder / "grade.json").read_text(encoding="utf-8"))
        rows.append({"case": case, "folder": folder.name, "checks": checks, "grade": grade})
    return rows


def _mean(xs: list[float]) -> float | None:
    xs = [x for x in xs if x is not None]
    return round(statistics.mean(xs), 3) if xs else None


def _median(xs: list[float]) -> float | None:
    xs = [x for x in xs if x is not None]
    return round(statistics.median(xs), 2) if xs else None


def _math_cell(c: dict) -> str:
    return f"{c['math_checked'] - len(c['math_errors'])}/{c['math_checked']}"


def summarize(rows: list[dict]) -> dict:
    first = [r for r in rows if r["case"].get("repeat", 1) == 1]
    judged = [r for r in first if r["checks"]["verdict"]]
    correct = [r for r in judged if r["checks"]["verdict"] in r["case"]["expect"]]

    pairs: dict[str, dict[str, int | None]] = {}
    for r in first:
        if r["case"].get("pair"):
            pairs.setdefault(r["case"]["pair"], {})[r["case"]["role"]] = r["checks"]["score"]
    pair_results = {
        name: {
            **p,
            "ok": p.get("strong") is not None and p.get("weak") is not None and p["strong"] - p["weak"] >= PAIR_MARGIN,
        }
        for name, p in pairs.items()
    }

    by_case: dict[str, list[dict]] = {}
    for r in rows:
        by_case.setdefault(r["case"]["id"], []).append(r)
    consistency = {}
    for cid, rs in by_case.items():
        if len(rs) > 1:
            verdicts = [x["checks"]["verdict"] for x in rs]
            scores = [x["checks"]["score"] for x in rs if x["checks"]["score"] is not None]
            consistency[cid] = {
                "runs": len(rs),
                "same_verdict": len(set(verdicts)) == 1,
                "score_spread": (max(scores) - min(scores)) if scores else None,
            }

    graded = [r for r in first if r["grade"]]
    math_checked = sum(r["checks"]["math_checked"] for r in first)
    math_errors = sum(len(r["checks"]["math_errors"]) for r in first)
    return {
        "date": date.today().isoformat(),
        "cases": len(first),
        "verdict_accuracy": {"correct": len(correct), "judged": len(judged)},
        "context_pairs": pair_results,
        "coverage": _mean([r["checks"]["coverage"] for r in first]),
        "cited_figure_share": _mean([r["checks"]["cited_figure_share"] for r in first]),
        "traceable_figure_share": _mean([r["checks"]["traceable_figure_share"] for r in first]),
        "math": {"checked": math_checked, "errors": math_errors},
        "competitors_with_pricing": _median([r["checks"]["competitors_with_pricing"] for r in first]),
        "kill_criteria_measurable": _mean([r["checks"]["kill_criteria_measurable"] for r in first]),
        "assumptions_measurable": _mean([r["checks"]["assumptions_measurable"] for r in first]),
        "rubric_average": _mean([r["grade"]["rubric_average"] for r in graded]),
        "citation_support": _mean([r["grade"]["citation_support"] for r in graded]),
        "graded_cases": len(graded),
        "median_cost_usd": _median([r["checks"]["cost_usd"] for r in first]),
        "median_minutes": _median([r["checks"]["minutes"] for r in first]),
        "consistency": consistency,
        "rows": [
            {
                "id": r["case"]["id"],
                "category": r["case"]["category"],
                "expect": r["case"]["expect"],
                "verdict": r["checks"]["verdict"],
                "correct": r["checks"]["verdict"] in r["case"]["expect"],
                "score": r["checks"]["score"],
                "coverage": r["checks"]["coverage"],
                "cited_figure_share": r["checks"]["cited_figure_share"],
                "math": _math_cell(r["checks"]),
                "competitors_with_pricing": r["checks"]["competitors_with_pricing"],
                "rubric_average": (r["grade"] or {}).get("rubric_average"),
                "citation_support": (r["grade"] or {}).get("citation_support"),
                "cost_usd": r["checks"]["cost_usd"],
                "minutes": r["checks"]["minutes"],
            }
            for r in first
        ],
    }


def _pct(x: float | None) -> str:
    return "–" if x is None else f"{x:.0%}"


def _num(x, fmt: str = "{}") -> str:
    return "–" if x is None else fmt.format(x)


def summary_markdown(s: dict) -> str:
    va = s["verdict_accuracy"]
    pairs_ok = sum(p["ok"] for p in s["context_pairs"].values())
    lines = [
        f"# VentureForge benchmark · {s['date']}",
        "",
        "| Metric | Result | Target |",
        "|---|---|---|",
        f"| Verdict matches label | {va['correct']} of {va['judged']} | ≥ 10 of 12 |",
        f"| Context pairs move in the right direction (≥ {PAIR_MARGIN} pts) | {pairs_ok} of {len(s['context_pairs'])} "
        f"| all |",
        f"| Coverage of required sections | {_pct(s['coverage'])} | 100% |",
        f"| Citation support (graded sample) | {_pct(s['citation_support'])} | ≥ 90% |",
        f"| Rubric average (1-5, graded) | {_num(s['rubric_average'], '{:.2f}')} | ≥ 4 |",
        f"| Arithmetic checks passing | {s['math']['checked'] - s['math']['errors']} of {s['math']['checked']} | all |",
        f"| Research figures with a citation | {_pct(s['cited_figure_share'])} | tracked |",
        f"| ...cited or labeled as an estimate | {_pct(s['traceable_figure_share'])} | tracked |",
        f"| Competitors with real pricing (median) | {_num(s['competitors_with_pricing'])} | ≥ 8 |",
        f"| Kill criteria that are measurable | {_pct(s['kill_criteria_measurable'])} | 100% |",
        f"| Median cost of a run | {_num(s['median_cost_usd'], '${:.2f}')} | ≤ $10 |",
        f"| Median time of a run | {_num(s['median_minutes'], '{:.0f} min')} | ≤ 15 min |",
        "",
        "## Cases",
        "",
        "| Case | Expected | Verdict | Score | Coverage | Math | Priced competitors | Rubric | Citations | Cost |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in s["rows"]:
        mark = "✅" if r["correct"] else "❌"
        lines.append(
            f"| {r['id']} | {' / '.join(r['expect'])} | {mark} {r['verdict'] or '–'} | {_num(r['score'])} | "
            f"{_pct(r['coverage'])} | {r['math']} | {r['competitors_with_pricing']} | "
            f"{_num(r['rubric_average'], '{:.1f}')} | {_pct(r['citation_support'])} | "
            f"{_num(r['cost_usd'], '${:.2f}')} |"
        )
    if s["context_pairs"]:
        lines += ["", "## Context pairs", "", "| Pair | Strong context | Weak context | OK |", "|---|---|---|---|"]
        for name, p in s["context_pairs"].items():
            lines.append(f"| {name} | {_num(p.get('strong'))} | {_num(p.get('weak'))} | {'✅' if p['ok'] else '❌'} |")
    if s["consistency"]:
        lines += ["", "## Consistency (repeated runs)", "", "| Case | Runs | Same verdict | Score spread |"]
        lines.append("|---|---|---|---|")
        for cid, c in s["consistency"].items():
            lines.append(
                f"| {cid} | {c['runs']} | {'yes' if c['same_verdict'] else 'no'} | {_num(c['score_spread'])} |"
            )
    return "\n".join(lines) + "\n"


# Regression gate used on prompt, schema, stage-graph and model changes (see docs/evaluation.md).
def compare(base: dict, new: dict) -> tuple[list[str], list[str]]:
    """Return (regressions, improvements) between two benchmark summaries."""
    regressions: list[str] = []
    improvements: list[str] = []

    def check(name: str, b, n, higher_is_better: bool = True, noise: float = 0.0) -> None:
        if b is None or n is None:
            return
        delta = n - b
        if abs(delta) <= noise:
            return
        better = delta > 0 if higher_is_better else delta < 0
        (improvements if better else regressions).append(f"{name}: {b} → {n}")

    acc_b = base["verdict_accuracy"]["correct"]
    acc_n = new["verdict_accuracy"]["correct"]
    check("verdict accuracy", acc_b, acc_n)
    check("coverage", base["coverage"], new["coverage"], noise=0.01)
    check("citation support", base["citation_support"], new["citation_support"], noise=0.03)
    check("rubric average", base["rubric_average"], new["rubric_average"], noise=0.2)
    check("arithmetic errors", base["math"]["errors"], new["math"]["errors"], higher_is_better=False)
    quality_up = bool(improvements)
    cost_b, cost_n = base["median_cost_usd"], new["median_cost_usd"]
    if cost_b and cost_n:
        if cost_n > cost_b * 1.15 and not quality_up:
            regressions.append(f"median cost: ${cost_b:.2f} → ${cost_n:.2f} (+{cost_n / cost_b - 1:.0%})")
        elif cost_n < cost_b * 0.95:
            improvements.append(f"median cost: ${cost_b:.2f} → ${cost_n:.2f} ({cost_n / cost_b - 1:.0%})")
    return regressions, improvements
