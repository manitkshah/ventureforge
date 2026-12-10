"""VentureForge command line interface."""

from __future__ import annotations

import json
import os
import platform
import sys
import time
from datetime import date
from pathlib import Path
from typing import Optional

import anthropic
import typer
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.table import Table

from . import __version__
from .ideate import ideas_markdown, ideate
from .llm import DEFAULT_MODEL, DEFAULT_SUMMARY_MODEL, EFFORTS, FAST_MODELS, LLM, Usage
from .pipeline import DEPTHS, HANDOFFS, ResearchRun, run_research
from .report import VERDICT_LABEL, load_run, prior_usage, save_run, slugify
from .stages import STAGES

app = typer.Typer(
    add_completion=False,
    no_args_is_help=True,
    rich_markup_mode="rich",
    help="VentureForge: deep research, vetting and launch plans for business ideas, powered by Claude.",
)
console = Console()

VERDICT_STYLE = {
    "GO": "bold green",
    "GO_WITH_CONDITIONS": "bold yellow",
    "PIVOT": "bold orange3",
    "NO_GO": "bold red",
}
ENV_MODEL = os.environ.get("VENTUREFORGE_MODEL", DEFAULT_MODEL)
DEFAULT_MAX_COST = float(os.environ.get("VENTUREFORGE_MAX_COST", "25"))


def _fail(msg: str, code: int = 2) -> typer.Exit:
    console.print(f"[red]{msg}[/red]")
    return typer.Exit(code)


def _read(text: Optional[str], file: Optional[Path], what: str, required: bool) -> str:
    value = file.read_text(encoding="utf-8") if file is not None else text or ""
    if required and not value.strip():
        raise _fail(f"Give the {what} as an argument or with --{what}-file.")
    return value


def _validate(
    depth: str, effort: Optional[str], max_cost: float, fast: bool = False, model: str = "", handoff: str = "condensed"
) -> None:
    if handoff not in HANDOFFS:
        raise _fail(f"--handoff must be one of: {', '.join(HANDOFFS)}")
    if fast and model not in FAST_MODELS:
        raise _fail(f"--fast is only available on: {', '.join(FAST_MODELS)}")
    if depth not in DEPTHS:
        raise _fail(f"--depth must be one of: {', '.join(DEPTHS)}")
    if effort is not None and effort not in EFFORTS:
        raise _fail(f"--effort must be one of: {', '.join(EFFORTS)}")
    if max_cost <= 0:
        raise _fail("--max-cost must be greater than 0")


def _has_credentials() -> bool:
    if os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN"):
        return True
    cfg = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "anthropic"
    return cfg.exists()


def _require_credentials() -> None:
    if not _has_credentials():
        raise _fail(
            "No Anthropic credentials found. Run `ant auth login`, or set ANTHROPIC_API_KEY "
            "(create a key at https://platform.claude.com). `vforge doctor` checks your setup."
        )


def _print_summary(run: ResearchRun, folder: Path, started: float) -> None:
    usage = run.usage
    console.print()
    v = run.verdict
    if v:
        style = VERDICT_STYLE.get(v["verdict"], "bold")
        console.print(
            Panel(
                f"[{style}]{VERDICT_LABEL.get(v['verdict'], v['verdict'])}[/]  ·  score {run.overall_score}/100"
                f"  ·  confidence {v['confidence']}\n\n{v['one_line_summary']}",
                title="Verdict",
                border_style=style.split()[-1],
            )
        )
    if run.errors:
        console.print(f"[yellow]{len(run.errors)} stage(s) incomplete: {', '.join(run.errors)}[/yellow]")
        if run.stopped:
            console.print(f"[yellow]Stopped because {run.stopped}.[/yellow]")
        console.print(f'[yellow]Finish it later with: vforge research --resume "{folder}"[/yellow]')
    console.print(
        f"[dim]{(time.monotonic() - started) / 60:.1f} min · "
        f"{usage.total_input_tokens:,} in ({usage.cache_hit_rate:.0%} from cache) / {usage.output_tokens:,} out tokens"
        f" · {usage.web_searches} searches · est. ${usage.cost(run.model):.2f} total[/dim]"
    )
    console.print(f'[dim]Per-stage cost: vforge cost "{folder}"[/dim]')
    console.print(f"\nReport: [bold]{folder / 'report.md'}[/bold]")


def _research(
    idea: str,
    context: str,
    *,
    depth: str,
    model: str,
    out: Path,
    fallbacks: bool,
    effort: Optional[str],
    max_cost: float,
    quiet: bool = False,
    fast: bool = False,
    resume_folder: Optional[Path] = None,
    existing: Optional[dict] = None,
    prior: Optional[Usage] = None,
    handoff: str = "condensed",
    summary_model: str = DEFAULT_SUMMARY_MODEL,
    card: Optional[dict] = None,
) -> ResearchRun:
    llm = LLM(
        model=model,
        effort=effort or DEPTHS[depth]["effort"],
        use_fallbacks=fallbacks,
        fast=fast,
        summary_model=summary_model,
    )
    started = time.monotonic()
    timers: dict[str, float] = {}

    def on_start(stage):
        timers[stage.key] = time.monotonic()
        console.print(f"[cyan]>[/cyan] {stage.title} ...")

    def on_done(stage, result):
        secs = time.monotonic() - timers[stage.key]
        console.print(
            f"[green]✓[/green] {stage.title} [dim]({secs:.0f}s, {result.usage.web_searches} searches, "
            f"{len(result.sources)} sources)[/dim]"
        )

    def on_error(stage, exc):
        console.print(f"[red]✗ {stage.title}: {exc}[/red]")

    def on_event(stage, msg):
        console.print(f"  [dim]{stage.key} · {msg[:110]}[/dim]")

    console.print(Panel.fit(idea.strip()[:400], title="VentureForge · researching", border_style="cyan"))
    console.print(
        f"[dim]model {model}{' (fast)' if fast else ''} · depth {depth} · effort {llm.effort} · "
        f"handoff {handoff} · budget ${max_cost:.2f}[/dim]"
    )
    if existing:
        names = ", ".join(s.title for s in STAGES if s.key in existing)
        console.print(f"[dim]Resuming: reusing {len(existing)} finished stage(s): {names}[/dim]")
    console.print()

    run = run_research(
        idea,
        context=context,
        depth=depth,
        llm=llm,
        on_start=on_start,
        on_done=on_done,
        on_error=on_error,
        on_event=None if quiet else on_event,
        existing=existing,
        max_cost=max_cost,
        prior_usage=prior,
        handoff=handoff,
        stage_usage=(card or {}).get("stage_usage"),
        prior_wall_seconds=float((card or {}).get("wall_seconds") or 0.0),
    )
    folder = save_run(run, out, resume_folder)
    _print_summary(run, folder, started)
    run.folder = folder  # type: ignore[attr-defined]
    return run


@app.command()
def research(
    idea: Optional[str] = typer.Argument(None, help="The business idea, in a sentence or a paragraph."),
    idea_file: Optional[Path] = typer.Option(
        None, "--idea-file", "-f", exists=True, dir_okay=False, help="Read the idea from a file."
    ),
    context: Optional[str] = typer.Option(
        None, "--context", "-c", help="Founder context: budget, skills, location, goals, timeline."
    ),
    context_file: Optional[Path] = typer.Option(
        None, "--context-file", exists=True, dir_okay=False, help="Read founder context from a file."
    ),
    depth: str = typer.Option("standard", "--depth", "-d", help="quick | standard | deep"),
    model: str = typer.Option(ENV_MODEL, "--model", "-m", help="Claude model ID (env: VENTUREFORGE_MODEL)."),
    effort: Optional[str] = typer.Option(None, "--effort", help="Override effort: low | medium | high | xhigh | max."),
    max_cost: float = typer.Option(
        DEFAULT_MAX_COST,
        "--max-cost",
        help="Stop starting new stages once estimated spend reaches this many USD (env: VENTUREFORGE_MAX_COST).",
    ),
    out: Path = typer.Option(Path("reports"), "--out", "-o", help="Folder for reports."),
    resume: Optional[Path] = typer.Option(
        None,
        "--resume",
        "-r",
        exists=True,
        file_okay=False,
        help="Finish an incomplete run, reusing its finished stages.",
    ),
    fallbacks: bool = typer.Option(
        True, "--fallbacks/--no-fallbacks", help="Retry on a fallback model if Claude declines a request."
    ),
    quiet: bool = typer.Option(False, "--quiet", "-q", help="Hide individual search queries."),
    fast: bool = typer.Option(
        False, "--fast", help="Use Claude fast mode: up to ~2.5x faster output at 2x token price (Opus 5.5)."
    ),
    handoff: str = typer.Option(
        "condensed",
        "--handoff",
        help="condensed: web-searching stages get short briefs of earlier stages (cheaper). full: full text.",
    ),
    summary_model: str = typer.Option(
        DEFAULT_SUMMARY_MODEL, "--summary-model", help="Model that writes the hand-off briefs."
    ),
):
    """Run the full research and vetting pipeline on one idea."""
    _validate(depth, effort, max_cost, fast, model, handoff)
    _require_credentials()
    ctx = _read(context, context_file, "context", False)
    if resume is not None:
        card, existing = load_run(resume)
        run = _research(
            card["idea"],
            ctx or card.get("context", ""),
            depth=card.get("depth", depth),
            model=card.get("model", model),
            out=resume.parent,
            fallbacks=fallbacks,
            effort=effort,
            max_cost=max_cost,
            quiet=quiet,
            fast=fast,
            resume_folder=resume,
            existing=existing,
            prior=prior_usage(card),
            handoff=card.get("handoff", handoff),
            summary_model=summary_model,
            card=card,
        )
    else:
        run = _research(
            _read(idea, idea_file, "idea", True),
            ctx,
            depth=depth,
            model=model,
            out=out,
            fallbacks=fallbacks,
            effort=effort,
            max_cost=max_cost,
            quiet=quiet,
            fast=fast,
            handoff=handoff,
            summary_model=summary_model,
        )
    if run.errors:
        raise typer.Exit(1)
    report = (run.folder / "report.md").read_text(encoding="utf-8")  # type: ignore[attr-defined]
    if sys.stdout.isatty() and len(report) < 4000:
        console.print(Markdown(report))


@app.command("ideate")
def ideate_cmd(
    theme: str = typer.Argument(..., help="A space, problem or constraint set, e.g. 'B2B tools for dental clinics'."),
    count: int = typer.Option(6, "--count", "-n", min=1, max=20, help="How many ideas to generate."),
    context: Optional[str] = typer.Option(None, "--context", "-c", help="Founder context: budget, skills, location."),
    context_file: Optional[Path] = typer.Option(None, "--context-file", exists=True, dir_okay=False),
    model: str = typer.Option(ENV_MODEL, "--model", "-m"),
    effort: str = typer.Option("high", "--effort"),
    out: Path = typer.Option(Path("reports"), "--out", "-o"),
    research_top: int = typer.Option(0, "--research-top", min=0, help="Then run full research on the top N ideas."),
    depth: str = typer.Option("standard", "--depth", "-d", help="Depth for --research-top runs."),
    max_cost: float = typer.Option(DEFAULT_MAX_COST, "--max-cost", help="Budget per research run, in USD."),
    fallbacks: bool = typer.Option(True, "--fallbacks/--no-fallbacks"),
    quiet: bool = typer.Option(False, "--quiet", "-q"),
    fast: bool = typer.Option(
        False, "--fast", help="Use Claude fast mode: up to ~2.5x faster output at 2x token price (Opus 5.5)."
    ),
):
    """Scan a space, generate business ideas and pre-screen them."""
    _validate(depth, effort, max_cost, fast, model)
    _require_credentials()
    ctx = _read(context, context_file, "context", False)
    llm = LLM(model=model, effort=effort, use_fallbacks=fallbacks, fast=fast)
    console.print(Panel.fit(theme, title="VentureForge · ideating", border_style="magenta"))
    with console.status("Scanning the space and generating ideas..."):
        result = ideate(
            theme,
            count=count,
            context=ctx,
            llm=llm,
            on_event=None if quiet else (lambda m: console.print(f"  [dim]{m[:110]}[/dim]")),
        )

    table = Table(title="Idea shortlist")
    for col in ("#", "Idea", "Pitch", "Attract.", "Feasib.", "Cost"):
        table.add_column(col)
    for n, i in enumerate(result.ideas, 1):
        table.add_row(str(n), i["name"], i["pitch"], str(i["attractiveness"]), str(i["feasibility"]), i["startup_cost"])
    console.print(table)

    out.mkdir(parents=True, exist_ok=True)
    stem = out / f"{date.today().isoformat()}-ideas-{slugify(theme)}"
    stem.with_suffix(".md").write_text(ideas_markdown(theme, result), encoding="utf-8")
    stem.with_suffix(".json").write_text(json.dumps(result.ideas, indent=2), encoding="utf-8")
    console.print(f"[dim]est. ${result.usage.cost(model):.2f}[/dim]\nIdeas: [bold]{stem.with_suffix('.md')}[/bold]")

    for i in result.ideas[:research_top]:
        idea_text = (
            f"{i['name']}: {i['pitch']}\nTarget customer: {i['target_customer']}\nProblem: {i['problem']}\n"
            f"Business model: {i['business_model']}"
        )
        console.rule(i["name"])
        _research(
            idea_text,
            ctx,
            depth=depth,
            model=model,
            out=out,
            fallbacks=fallbacks,
            effort=None,
            max_cost=max_cost,
            quiet=quiet,
            fast=fast,
        )


eval_app = typer.Typer(no_args_is_help=True, help="Measure report quality: checks, grading and the benchmark.")
app.add_typer(eval_app, name="eval")


def _check_table(c: dict) -> Table:
    t = Table(title=f"Checks · {Path(c['folder']).name}", show_header=False)
    t.add_column("Metric")
    t.add_column("Result", justify="right")
    rows = [
        ("Verdict / score", f"{c['verdict']} · {c['score']}/100 (recomputed {c['score_recomputed']})"),
        ("Coverage of required sections", f"{c['coverage']:.0%}"),
        ("Research figures with a citation", f"{c['cited_figure_share']:.0%}"),
        ("...cited or labeled as an estimate", f"{c['traceable_figure_share']:.0%}"),
        ("Citations per 1k words", str(c["citations_per_1k_words"])),
        ("Unique sources / domains", f"{c['unique_sources']} / {c['unique_domains']}"),
        ("Named competitors (with pricing)", f"{c['named_competitors']} ({c['competitors_with_pricing']})"),
        ("Kill criteria measurable", f"{c['kill_criteria_measurable']:.0%} of {c['kill_criteria']}"),
        ("Assumptions with numeric thresholds", f"{c['assumptions_measurable']:.0%} of {c['assumptions']}"),
        ("Arithmetic checks passing", f"{c['math_checked'] - len(c['math_errors'])} of {c['math_checked']}"),
        ("Cost / time", f"${c['cost_usd']} · {c['minutes'] if c['minutes'] is not None else '–'} min"),
    ]
    for k, v in rows:
        t.add_row(k, v)
    return t


@eval_app.command("check")
def eval_check(
    folder: Path = typer.Argument(..., exists=True, file_okay=False, help="A report folder."),
    grade: bool = typer.Option(False, "--grade", help="Also grade with Claude (rubric + citation audit; costs money)."),
    citations: int = typer.Option(20, "--citations", help="Citations to audit when grading."),
    grader_model: str = typer.Option("claude-sonnet-5-5", "--grader-model", help="Model that grades."),
):
    """Check one report: coverage, citations, arithmetic, specificity, actionability."""
    from .evals.checks import check_report
    from .evals.grader import grade_report

    c = check_report(folder).to_dict()
    (folder / "checks.json").write_text(json.dumps(c, indent=2), encoding="utf-8")
    console.print(_check_table(c))
    for e in c["math_errors"]:
        console.print(
            f"[yellow]Arithmetic:[/yellow] {e['line']} [dim](stated {e['expected']}, computed {e['computed']})[/dim]"
        )
    for stage, missing in c["coverage_missing"].items():
        console.print(f"[yellow]Missing in {stage}:[/yellow] {', '.join(missing)}")
    if grade:
        _require_credentials()
        with console.status("Grading..."):
            g = grade_report(folder, LLM(model=grader_model, effort="medium"), citations=citations)
        for dim, score in g.rubric.items():
            console.print(f"{dim:22} {score}/5  [dim]{g.rubric_rationale[dim][:100]}[/dim]")
        support = "–" if g.citation_support is None else f"{g.citation_support:.0%}"
        console.print(
            f"Rubric average {g.rubric_average} · citation support {support} · grading cost ${g.cost_usd:.2f}"
        )
    console.print(f"[dim]Saved {folder / 'checks.json'}[/dim]")


@eval_app.command("benchmark")
def eval_benchmark(
    out: Path = typer.Option(
        None, "--out", "-o", help="Folder for runs (default evals/runs/<date>). Re-run to resume."
    ),
    cases: Optional[str] = typer.Option(None, "--cases", help="Comma-separated case ids (default: all 12)."),
    repeat: int = typer.Option(1, "--repeat", min=1, max=5, help="Runs per case, to measure consistency."),
    depth: str = typer.Option("standard", "--depth", "-d"),
    model: str = typer.Option(ENV_MODEL, "--model", "-m"),
    handoff: str = typer.Option("condensed", "--handoff"),
    max_cost: float = typer.Option(DEFAULT_MAX_COST, "--max-cost", help="Budget per run, in USD."),
    max_total_cost: float = typer.Option(200.0, "--max-total-cost", help="Stop starting runs past this total, in USD."),
    grade: bool = typer.Option(True, "--grade/--no-grade", help="Grade each report with Claude."),
    grader_model: str = typer.Option("claude-sonnet-5-5", "--grader-model"),
    cases_file: Optional[Path] = typer.Option(None, "--cases-file", exists=True, dir_okay=False),
):
    """Run the benchmark ideas, check and grade every report, and write summary.md."""
    from .evals.benchmark import load_cases, run_benchmark

    _validate(depth, None, max_cost, False, model, handoff)
    _require_credentials()
    bench = load_cases(cases_file)
    chosen = bench["cases"]
    if cases:
        ids = {c.strip() for c in cases.split(",")}
        chosen = [c for c in chosen if c["id"] in ids]
        if unknown := ids - {c["id"] for c in chosen}:
            raise _fail(f"Unknown case ids: {', '.join(sorted(unknown))}")
    out = out or Path("evals/runs") / date.today().isoformat()
    console.print(
        f"[bold]Benchmark[/bold]: {len(chosen)} case(s) × {repeat} · {model} · {depth} · handoff {handoff} · "
        f"total budget ${max_total_cost:.0f} → {out}"
    )
    llm = LLM(model=model, effort=DEPTHS[depth]["effort"])
    _, stopped = run_benchmark(
        chosen,
        out_dir=out,
        llm=llm,
        depth=depth,
        repeat=repeat,
        max_cost_per_run=max_cost,
        max_total_cost=max_total_cost,
        handoff=handoff,
        on_case=lambda name, what: console.print(f"[cyan]>[/cyan] {name} ({what})"),
    )
    if stopped:
        console.print(f"[yellow]Stopped: {stopped}. Re-run the same command to continue.[/yellow]")
    _write_summary(out, grader=LLM(model=grader_model, effort="medium") if grade else None)


def _write_summary(out: Path, grader: Optional[LLM] = None, regrade: bool = False) -> dict:
    from .evals.benchmark import case_folders, evaluate_folders, summarize, summary_markdown

    folders = case_folders(out)
    with console.status(f"Checking{' and grading' if grader else ''} {len(folders)} report(s)..."):
        rows = evaluate_folders(folders, grader=grader, regrade=regrade)
    s = summarize(rows)
    (out / "summary.json").write_text(json.dumps(s, indent=2), encoding="utf-8")
    md = summary_markdown(s)
    (out / "summary.md").write_text(md, encoding="utf-8")
    console.print(Markdown(md))
    console.print(f"[dim]Saved {out / 'summary.md'}[/dim]")
    return s


@eval_app.command("summarize")
def eval_summarize(
    out: Path = typer.Argument(..., exists=True, file_okay=False, help="A benchmark folder."),
    grade: bool = typer.Option(False, "--grade", help="Grade reports that have no grade.json yet."),
    regrade: bool = typer.Option(False, "--regrade", help="Grade every report again."),
    grader_model: str = typer.Option("claude-sonnet-5-5", "--grader-model"),
):
    """Re-check a benchmark folder and rewrite its summary (grading is optional)."""
    if grade or regrade:
        _require_credentials()
    _write_summary(out, LLM(model=grader_model, effort="medium") if (grade or regrade) else None, regrade)


@eval_app.command("compare")
def eval_compare(
    base: Path = typer.Argument(..., exists=True, help="Baseline benchmark folder or summary.json."),
    new: Path = typer.Argument(..., exists=True, help="New benchmark folder or summary.json."),
):
    """Compare two benchmark summaries; exits 1 if quality regressed or cost rose without a quality gain."""
    from .evals.benchmark import compare

    def load(p: Path) -> dict:
        return json.loads((p / "summary.json" if p.is_dir() else p).read_text(encoding="utf-8"))

    regressions, improvements = compare(load(base), load(new))
    for line in improvements:
        console.print(f"[green]▲ {line}[/green]")
    for line in regressions:
        console.print(f"[red]▼ {line}[/red]")
    if not regressions and not improvements:
        console.print("No change beyond noise.")
    if regressions:
        raise typer.Exit(1)


@app.command()
def cost(
    folder: Path = typer.Argument(..., exists=True, file_okay=False, help="A report folder."),
):
    """Show where a run's money and time went, stage by stage."""
    card, _ = load_run(folder)
    model = card.get("model", DEFAULT_MODEL)
    per_stage = card.get("stage_usage") or {}
    table = Table(title=f"Cost by stage · {model} · handoff {card.get('handoff', 'full')}")
    for col in ("Stage", "Input tok", "From cache", "Output tok", "Searches", "Time", "Cost"):
        table.add_column(col, justify="right" if col != "Stage" else "left")
    for s in STAGES:
        d = per_stage.get(s.key)
        if not d:
            continue
        u = Usage.from_dict(d)
        table.add_row(
            s.title,
            f"{u.total_input_tokens:,}",
            f"{u.cache_hit_rate:.0%}",
            f"{u.output_tokens:,}",
            str(u.web_searches),
            f"{u.seconds:.0f}s",
            f"${d.get('estimated_cost_usd', u.cost(model)):.2f}",
        )
    total = card.get("usage") or {}
    table.add_row(
        "[bold]Total[/bold]",
        "",
        "",
        "",
        str(total.get("web_searches", "")),
        f"{(card.get('wall_seconds') or 0) / 60:.0f} min wall" if card.get("wall_seconds") else "",
        f"[bold]${total.get('estimated_cost_usd', 0):.2f}[/bold]",
    )
    console.print(table)
    if not per_stage:
        console.print("[dim]This run was saved before v0.3, so only its total is recorded.[/dim]")


@app.command()
def stages():
    """List the research pipeline's stages."""
    table = Table(title="VentureForge pipeline")
    for col in ("#", "Stage", "Uses", "Web"):
        table.add_column(col)
    for n, s in enumerate(STAGES, 1):
        table.add_row(str(n), s.title, ", ".join(s.deps) or "-", "yes" if s.web else "no")
    console.print(table)
    console.print("[dim]Stages whose inputs are ready run in parallel.[/dim]")


@app.command()
def doctor(
    model: str = typer.Option(ENV_MODEL, "--model", "-m", help="Model to check access to."),
):
    """Check your setup: Python, credentials and access to the model (no tokens are spent)."""
    ok = True
    py = sys.version_info
    py_ok = py >= (3, 10)
    ok &= py_ok
    console.print(f"{'[green]✓' if py_ok else '[red]✗'}[/] Python {platform.python_version()} (needs 3.10+)")
    console.print(f"[green]✓[/] anthropic SDK {anthropic.__version__}")
    creds = _has_credentials()
    ok &= creds
    if creds:
        console.print("[green]✓[/] Anthropic credentials found")
    else:
        console.print("[red]✗[/] No credentials: run `ant auth login` or set ANTHROPIC_API_KEY")
    if creds:
        try:
            info = anthropic.Anthropic().models.retrieve(model)
            console.print(f"[green]✓[/] Access to {info.id}")
        except anthropic.AuthenticationError:
            ok = False
            console.print("[red]✗[/] The API rejected your credentials. Check the key or run `ant auth login` again.")
        except anthropic.NotFoundError:
            ok = False
            console.print(f"[red]✗[/] Model {model} not found or not available to your account.")
        except anthropic.APIConnectionError as exc:
            ok = False
            console.print(f"[red]✗[/] Could not reach the Anthropic API: {exc}")
        except anthropic.APIStatusError as exc:
            ok = False
            console.print(f"[red]✗[/] API error {exc.status_code}: {exc.message}")
    console.print(
        "[dim]Note: API credit balance can't be checked here; see https://platform.claude.com/settings/billing[/dim]"
    )
    if not ok:
        raise typer.Exit(1)


def _version_callback(value: bool) -> None:
    if value:
        console.print(f"VentureForge {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        False, "--version", "-V", callback=_version_callback, is_eager=True, help="Show the version and exit."
    ),
) -> None:
    """VentureForge: deep research, vetting and launch plans for business ideas, powered by Claude."""


if __name__ == "__main__":
    app()
