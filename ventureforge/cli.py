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
from .llm import DEFAULT_MODEL, EFFORTS, FAST_MODELS, LLM, Usage
from .pipeline import DEPTHS, ResearchRun, run_research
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


def _validate(depth: str, effort: Optional[str], max_cost: float, fast: bool = False, model: str = "") -> None:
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
        f"{usage.input_tokens + usage.cache_read_tokens:,} in / {usage.output_tokens:,} out tokens · "
        f"{usage.web_searches} searches · est. ${usage.cost(run.model):.2f} total[/dim]"
    )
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
) -> ResearchRun:
    llm = LLM(model=model, effort=effort or DEPTHS[depth]["effort"], use_fallbacks=fallbacks, fast=fast)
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
        f"budget ${max_cost:.2f}[/dim]"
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
):
    """Run the full research and vetting pipeline on one idea."""
    _validate(depth, effort, max_cost, fast, model)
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
