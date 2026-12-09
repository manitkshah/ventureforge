"""VentureForge command line interface."""

from __future__ import annotations

import json
import os
import sys
import time
from datetime import date
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.table import Table

from . import __version__
from .ideate import ideas_markdown, ideate
from .llm import DEFAULT_MODEL, LLM
from .pipeline import DEPTHS, run_research
from .report import VERDICT_LABEL, load_run, save_run, slugify
from .stages import STAGES

app = typer.Typer(
    add_completion=False,
    no_args_is_help=True,
    help="VentureForge: deep research, vetting and launch plans for business ideas, powered by Claude.",
)
console = Console()

VERDICT_STYLE = {"GO": "bold green", "GO_WITH_CONDITIONS": "bold yellow", "PIVOT": "bold orange3", "NO_GO": "bold red"}


def _read(text: Optional[str], file: Optional[Path], what: str, required: bool) -> str:
    if file is not None:
        return file.read_text(encoding="utf-8")
    if text:
        return text
    if required:
        console.print(f"[red]Give the {what} as an argument or with --{what}-file.[/red]")
        raise typer.Exit(2)
    return ""


def _check_credentials() -> None:
    if not (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")):
        cfg = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "anthropic"
        if not cfg.exists():
            console.print(
                "[yellow]No Anthropic credentials found. Run `ant auth login`, or set ANTHROPIC_API_KEY "
                "(see README). Trying anyway...[/yellow]"
            )


def _research(
    idea: str,
    context: str,
    depth: str,
    model: str,
    out: Path,
    fallbacks: bool,
    effort: Optional[str],
    resume_folder: Optional[Path] = None,
    existing: Optional[dict] = None,
) -> Path:
    llm = LLM(model=model, effort=effort or DEPTHS[depth]["effort"], use_fallbacks=fallbacks)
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
    console.print(f"[dim]model {model} · depth {depth} · effort {llm.effort}[/dim]")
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
        on_event=on_event,
        existing=existing,
    )
    folder = save_run(run, out, resume_folder)
    usage = run.usage

    console.print()
    v = run.verdict
    if v:
        label = VERDICT_LABEL.get(v["verdict"], v["verdict"])
        console.print(
            Panel(
                f"[{VERDICT_STYLE.get(v['verdict'], 'bold')}]{label}[/]  ·  score {run.overall_score}/100  ·  "
                f"confidence {v['confidence']}\n\n{v['one_line_summary']}",
                title="Verdict",
                border_style=VERDICT_STYLE.get(v["verdict"], "white").split()[-1],
            )
        )
    if run.errors:
        console.print(f"[yellow]{len(run.errors)} stage(s) incomplete: {', '.join(run.errors)}[/yellow]")
        console.print(f"[yellow]Fix the cause, then finish it with: vforge research --resume \"{folder}\"[/yellow]")
    console.print(
        f"[dim]{(time.monotonic() - started) / 60:.1f} min · {usage.input_tokens + usage.cache_read_tokens:,} in / "
        f"{usage.output_tokens:,} out tokens · {usage.web_searches} searches · est. ${usage.cost(model):.2f}[/dim]"
    )
    console.print(f"\nReport: [bold]{folder / 'report.md'}[/bold]")
    return folder


@app.command()
def research(
    idea: Optional[str] = typer.Argument(None, help="The business idea, in a sentence or a paragraph."),
    idea_file: Optional[Path] = typer.Option(None, "--idea-file", "-f", exists=True, help="Read the idea from a file."),
    context: Optional[str] = typer.Option(None, "--context", "-c", help="Founder context: budget, skills, location, goals, timeline."),
    context_file: Optional[Path] = typer.Option(None, "--context-file", exists=True, help="Read founder context from a file."),
    depth: str = typer.Option("standard", "--depth", "-d", help="quick | standard | deep"),
    model: str = typer.Option(DEFAULT_MODEL, "--model", "-m", help="Claude model ID."),
    effort: Optional[str] = typer.Option(None, "--effort", help="Override effort: low | medium | high | xhigh | max."),
    out: Path = typer.Option(Path("reports"), "--out", "-o", help="Folder for reports."),
    fallbacks: bool = typer.Option(True, "--fallbacks/--no-fallbacks", help="Retry on a fallback model if Claude declines."),
    resume: Optional[Path] = typer.Option(
        None, "--resume", "-r", exists=True, file_okay=False, help="Finish an incomplete run: reuse its completed stages."
    ),
):
    """Run the full research and vetting pipeline on one idea."""
    if resume is not None:
        _check_credentials()
        card, existing = load_run(resume)
        _research(
            card["idea"],
            context if context is not None else card.get("context", ""),
            card.get("depth", depth),
            card.get("model", model),
            resume.parent,
            fallbacks,
            effort,
            resume_folder=resume,
            existing=existing,
        )
        return
    if depth not in DEPTHS:
        console.print(f"[red]--depth must be one of: {', '.join(DEPTHS)}[/red]")
        raise typer.Exit(2)
    _check_credentials()
    folder = _research(
        _read(idea, idea_file, "idea", True),
        _read(context, context_file, "context", False),
        depth,
        model,
        out,
        fallbacks,
        effort,
    )
    report = (folder / "report.md").read_text(encoding="utf-8")
    if sys.stdout.isatty() and len(report) < 4000:
        console.print(Markdown(report))


@app.command("ideate")
def ideate_cmd(
    theme: str = typer.Argument(..., help="A space, problem or constraint set, e.g. 'B2B tools for dental clinics'."),
    count: int = typer.Option(6, "--count", "-n", help="How many ideas to generate."),
    context: Optional[str] = typer.Option(None, "--context", "-c", help="Founder context: budget, skills, location, goals."),
    context_file: Optional[Path] = typer.Option(None, "--context-file", exists=True),
    model: str = typer.Option(DEFAULT_MODEL, "--model", "-m"),
    effort: str = typer.Option("high", "--effort"),
    out: Path = typer.Option(Path("reports"), "--out", "-o"),
    research_top: int = typer.Option(0, "--research-top", help="Then run full research on the top N ideas."),
    depth: str = typer.Option("standard", "--depth", "-d", help="Depth for --research-top runs."),
    fallbacks: bool = typer.Option(True, "--fallbacks/--no-fallbacks"),
):
    """Scan a space, generate business ideas and pre-screen them."""
    _check_credentials()
    ctx = _read(context, context_file, "context", False)
    llm = LLM(model=model, effort=effort, use_fallbacks=fallbacks)
    console.print(Panel.fit(theme, title="VentureForge · ideating", border_style="magenta"))
    with console.status("Scanning the space and generating ideas..."):
        result = ideate(theme, count=count, context=ctx, llm=llm, on_event=lambda m: console.print(f"  [dim]{m[:110]}[/dim]"))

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
        _research(idea_text, ctx, depth, model, out, fallbacks, None)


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
def version():
    """Print the version."""
    console.print(f"VentureForge {__version__}")


if __name__ == "__main__":
    app()
