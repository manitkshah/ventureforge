"""Offline tests for the evaluation harness."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from test_pipeline import FakeClient, FakeStream, msg, text
from typer.testing import CliRunner

from ventureforge.cli import app
from ventureforge.evals.benchmark import compare, evaluate_folders, load_cases, run_benchmark, summarize
from ventureforge.evals.checks import check_arithmetic, check_report
from ventureforge.evals.grader import RUBRIC, sample_citations
from ventureforge.llm import LLM

FIXSMITH = Path(__file__).parent.parent / "examples" / "fixsmith"


def test_arithmetic_checker():
    bad = check_arithmetic("Revenue: 1,000 users × $20 = $25,000")
    assert len(bad) == 1 and not bad[0].ok
    assert check_arithmetic("| SAM | 16–25M × 48% × 65% = 5–7.8M |")[0].ok  # ranges, % and rounding
    assert check_arithmetic("Payback: $2 ÷ 0.10 = **$20**")[0].ok
    assert check_arithmetic("Fee + 15% avoided visits × $30 ≈ **$32M**") == []  # prose, not arithmetic
    assert check_arithmetic("No numbers here = none") == []


def test_checks_on_the_published_example():
    c = check_report(FIXSMITH)
    assert c.verdict == "PIVOT" and c.score == c.score_recomputed == 39
    assert c.coverage == 1.0
    assert c.math_checked >= 10 and c.math_errors == []
    assert c.named_competitors >= 8 and c.competitors_with_pricing >= 8
    assert c.kill_criteria_measurable == 1.0
    assert 0 < c.cited_figure_share <= c.traceable_figure_share <= 1


def test_citation_sample_prefers_figures_and_is_deterministic():
    a = sample_citations(FIXSMITH, 10, seed=1)
    assert a == sample_citations(FIXSMITH, 10, seed=1)
    assert len(a) == 10 and all(c["url"].startswith("http") for c in a)
    assert all(c["has_figure"] for c in a)


def test_cases_are_well_formed():
    cases = load_cases()["cases"]
    assert len(cases) == 12 and len({c["id"] for c in cases}) == 12
    pairs = {}
    for c in cases:
        assert c["expect"] and set(c["expect"]) <= {"GO", "GO_WITH_CONDITIONS", "PIVOT", "NO_GO"}
        if c["category"] == "context_pair":
            pairs.setdefault(c["pair"], set()).add(c["role"])
    assert all(roles == {"strong", "weak"} for roles in pairs.values())


class GraderClient(FakeClient):
    """Answers the grader's rubric and citation-audit requests too."""

    def stream(self, **params):
        fmt = params.get("output_config", {}).get("format")
        props = fmt["schema"]["properties"] if fmt else {}
        if "results" in props:
            prompt = params["messages"][0]["content"]
            ids = [int(x.split("]")[0]) for x in prompt.split("[")[1:] if x.split("]")[0].isdigit()]
            results = [{"id": i, "verdict": "supported" if i % 4 else "partial", "note": "ok"} for i in ids]
            return FakeStream(msg([text(json.dumps({"results": results}))]))
        if "scores" in props and "verdict" not in props:
            scores = [{"dimension": d, "score": 4, "rationale": "fine"} for d in RUBRIC]
            return FakeStream(msg([text(json.dumps({"scores": scores}))]))
        return super().stream(**params)


def test_benchmark_runs_resumes_grades_and_summarizes(tmp_path):
    cases = [c for c in load_cases()["cases"] if c["id"] in ("bad-pet-social", "good-hood-cleaning")]
    client = FakeClient()
    folders, stopped = run_benchmark(cases, out_dir=tmp_path, llm=LLM(client=client), repeat=2)
    assert stopped is None and len(folders) == 4
    calls = len(client.calls)

    # Finished runs are skipped on a second invocation.
    run_benchmark(cases, out_dir=tmp_path, llm=LLM(client=client), repeat=2)
    assert len(client.calls) == calls

    rows = evaluate_folders(folders, grader=LLM(client=GraderClient(), model="claude-sonnet-5-5"), citations=4)
    s = summarize(rows)
    # The fake always says GO_WITH_CONDITIONS: right for the good idea, wrong for the bad one.
    assert s["verdict_accuracy"] == {"correct": 1, "judged": 2}
    assert s["rubric_average"] == 4.0
    assert s["graded_cases"] == 2
    assert s["consistency"]["bad-pet-social"]["same_verdict"] is True
    assert (folders[0] / "grade.json").exists() and (folders[0] / "checks.json").exists()


def test_budget_stops_the_benchmark(tmp_path):
    cases = load_cases()["cases"][:3]
    folders, stopped = run_benchmark(cases, out_dir=tmp_path, llm=LLM(client=FakeClient()), max_total_cost=0.01)
    assert len(folders) == 1 and "budget" in stopped


def test_compare_flags_regressions_and_cost_without_quality():
    base = {
        "verdict_accuracy": {"correct": 10},
        "coverage": 1.0,
        "citation_support": 0.9,
        "rubric_average": 4.1,
        "math": {"errors": 0},
        "median_cost_usd": 10.0,
    }
    worse = dict(base, citation_support=0.8, median_cost_usd=12.0)
    reg, _ = compare(base, worse)
    assert any("citation support" in r for r in reg) and any("median cost" in r for r in reg)
    cheaper = dict(base, median_cost_usd=7.0)
    reg, imp = compare(base, cheaper)
    assert not reg and any("median cost" in i for i in imp)


def test_cli_eval_check_and_cost(tmp_path):
    folder = tmp_path / "fixsmith"
    shutil.copytree(FIXSMITH, folder)
    runner = CliRunner()
    res = runner.invoke(app, ["eval", "check", str(folder)])
    assert res.exit_code == 0, res.output
    assert "Coverage" in res.output and (folder / "checks.json").exists()
    res = runner.invoke(app, ["cost", str(folder)])
    assert res.exit_code == 0 and "16.89" in res.output
