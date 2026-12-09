# VentureForge

**Find out if your business idea is worth building before you spend months on it.**

[![CI](https://github.com/manitkshah/ventureforge/actions/workflows/ci.yml/badge.svg)](https://github.com/manitkshah/ventureforge/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%20|%203.11%20|%203.12%20|%203.13-blue)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
![Powered by Claude](https://img.shields.io/badge/powered%20by-Claude-D97757)

VentureForge is an open-source AI research agent that does the diligence a good venture analyst
would do on a business idea. It sizes the market, tears down competitors, looks for real demand
signals, models unit economics, maps risks, and gives a **GO / PIVOT / NO-GO verdict with a
scorecard**. Then it writes the go-to-market strategy and a 30/60/90-day plan to act on.

Every claim is meant to be sourced, every estimate shows its math, and the verdict is allowed to be "no".

```console
$ vforge research "AI bookkeeping for independent restaurants" \
    --context "Solo technical founder, $15k budget, Toronto, wants profit within 12 months"

> Idea Framing ...
✓ Idea Framing (52s, 4 searches, 23 sources)
> Market Analysis ...  > Competitive Landscape ...  > Customer & Demand Signals ...
  ...
╭─ Verdict ────────────────────────────────────────────────────╮
│ GO, with conditions  ·  score 64/100  ·  confidence medium    │
╰──────────────────────────────────────────────────────────────╯
Report: reports/2026-12-09-ai-bookkeeping-for-independent-restaurants/report.md
```
<sub>Illustrative output. **See a real, full report: [Fixsmith, an AI home-repair assistant](examples/README.md) (verdict: PIVOT, 39/100).**</sub>

## Why VentureForge

Most ideas fail for reasons that were knowable up front: the market is too small, a well-funded
competitor already owns it, or customers won't pay enough to cover the cost of acquiring them.
Finding that out normally takes days of scattered research, so most people skip it. Asking a
general chatbot gets you confident, unsourced, generic answers.

VentureForge is built around five product principles:

- **Evidence over eloquence.** Live web research on every stage, inline citations, and a list of
  every source consulted.
- **Honest by design.** A skeptical analyst persona, an explicit NO-GO option, and kill criteria
  that tell you when to stop.
- **Ends in action.** Assumptions to validate with pass/fail thresholds, the cheapest test for
  each, and a week-by-week plan.
- **Context matters.** Your budget, skills and location change the verdict, because the same idea
  can be right for one founder and wrong for another.
- **Predictable cost.** Budget caps, cost reporting on every run, and resumable runs, so a
  failure never wastes money.

## What you get

| # | Stage | Output |
|---|---|---|
| 1 | **Idea Framing** | Sharpened hypothesis, beachhead customer, job to be done, why now, riskiest assumptions |
| 2 | **Market Analysis** | TAM / SAM / SOM, top-down *and* bottom-up with the math; growth and trends |
| 3 | **Competitive Landscape** | 8-15 named competitors, pricing table, review mining, white space, incumbent response |
| 4 | **Customer & Demand Signals** | Where customers complain, search and spend signals, personas, interview script |
| 5 | **Business Model & Unit Economics** | Pricing, CAC / LTV / payback, 3-year scenarios, break-even, sensitivity |
| 6 | **Risks & Regulatory** | Compliance requirements, risk register, look-alike failures and why |
| 7 | **Viability Verdict** | GO / GO with conditions / PIVOT / NO-GO, 10-dimension scorecard, weighted 0-100 score |
| 8 | **Strategy & Go-to-Market** | Positioning, wedge, pricing, top 3 channels, first 100 customers, moat |
| 9 | **Implementation Plan** | Validation sprint, MVP scope and stack, 30/60/90-day plan, budget, KPIs, decision gates |

There's also an **ideation mode**: point it at a space you know and it scans for opportunities,
proposes ideas, pre-screens them, and can hand the best ones to the full pipeline.

## Quick start

Requires Python 3.10+ and a [Claude API](https://platform.claude.com) account. API usage is billed
separately from a claude.ai subscription.

```bash
git clone https://github.com/manitkshah/ventureforge.git
cd ventureforge
python -m venv .venv && source .venv/bin/activate
pip install -e .

ant auth login                 # browser sign-in, or: export ANTHROPIC_API_KEY=sk-ant-...
vforge doctor                  # checks your setup without spending tokens
vforge research "Your idea in a sentence or a paragraph" --context "budget, skills, location, goals"
```

## Usage

```bash
# Research one idea (longer text can come from files)
vforge research --idea-file idea.md --context-file me.md

# A faster, cheaper first pass, or a more thorough one
vforge research "..." --depth quick
vforge research "..." --depth deep --max-cost 40

# Generate ideas in a space, then fully research the best one
vforge ideate "B2B software for veterinary clinics" -n 8 --context "ex-vet tech, can code" --research-top 1

# Finish a run that stopped (budget reached, out of credit, Ctrl-C)
vforge research --resume reports/2026-12-09-your-idea
```

| Option | Default | Notes |
|---|---|---|
| `--depth quick\|standard\|deep` | `standard` | Searches per stage (4 / 8 / 15) and effort (medium / high / xhigh) |
| `--context` / `--context-file` | | Founder context. Strongly recommended. |
| `--max-cost` | `$25` | Stops starting new stages at this estimated spend; resumable (env `VENTUREFORGE_MAX_COST`) |
| `--resume FOLDER` | | Finish an incomplete run, reusing its finished stages |
| `--model` | `claude-opus-5-5` | Any Claude model ID (env `VENTUREFORGE_MODEL`), e.g. `claude-sonnet-5-5` for cheaper runs |
| `--effort` | by depth | `low`, `medium`, `high`, `xhigh`, `max` |
| `--out` | `reports/` | Where reports are written |
| `--fast` | off | Claude fast mode on Opus 5.5: up to ~2.5x faster output at 2x token price |
| `--quiet` | off | Hide individual search queries |
| `--no-fallbacks` | fallbacks on | If Claude declines a request, the API retries on a fallback model; this turns that off |

Each run writes a folder containing `report.md` (verdict first, then the evidence, then every
source), `scorecard.json` (verdict, scores, profitability snapshot, usage and cost) and `stages/`
(each stage's raw output and sources).

## Cost and time

A `standard` run makes 9 Claude requests and roughly 40-70 web searches. Most of the cost is
input tokens, since search results, fetched pages and earlier stages are read into context.

**Measured:** the [Fixsmith example](examples/README.md) took about 28 minutes and cost about
**$17** at `standard` depth on Claude Opus 5.5, on v0.1, before prompt caching was added.

To spend less or go faster:
- `--depth quick` uses fewer searches and lower effort.
- `--model claude-sonnet-5-5` halves token prices.
- `--fast` speeds up output about 2.5x, at 2x the token price.
- `--max-cost` caps spend, and `--resume` means a stopped run never pays twice.

Every run prints its token usage and estimated cost. See [anthropic.com/pricing](https://www.anthropic.com/pricing)
for current rates.

## How it works

```mermaid
flowchart LR
    F[1 Framing] --> M[2 Market] & C[3 Competitors] & D[4 Demand]
    M & C --> E[5 Economics] & R[6 Risks]
    D & E & R --> V[7 Verdict]
    V --> S[8 Strategy] --> P[9 Plan]
```

Each stage is one streamed request to Claude with Anthropic's server-side web search and fetch,
adaptive thinking and prompt caching. Stages whose inputs are ready run in parallel, and each
receives the research it depends on. The verdict is schema-validated JSON, and the 0-100 score is
a weighted average computed in code, so it's consistent and you can re-weight it.

## Documentation

| Doc | What's in it |
|---|---|
| [Product requirements](docs/prd.md) | Problem, personas, jobs to be done, goals and non-goals, requirements, success metrics, risks, dogfooding learnings |
| [Decision log](docs/decisions.md) | Key product and technical decisions, alternatives and trade-offs |
| [Architecture](docs/architecture.md) | Modules, data flow, reliability and cost design |
| [Evaluation plan](docs/evaluation.md) | How report quality is measured and protected from regressions |
| [Roadmap](docs/roadmap.md) | Now / Next / Later |
| [Changelog](CHANGELOG.md) | Release history |

## Customize it

The methodology lives in plain Python in [`ventureforge/stages.py`](ventureforge/stages.py):

- **Change what a stage investigates** by editing its `instructions`.
- **Add a stage** by appending a `Stage(...)` with its dependencies; the scheduler handles the rest.
- **Re-weight the score** with `SCORE_WEIGHTS`, for example to weigh capital efficiency more if
  you're bootstrapping.

## Contributing

Issues and pull requests are welcome. The test suite runs offline, so you can contribute without
an API key. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Privacy and security

Your idea and context are sent only to the Anthropic API to do the research, and reports are
saved locally. VentureForge never writes your API key to disk. See [SECURITY.md](SECURITY.md).

## Disclaimer

VentureForge produces AI-generated research. It can be wrong, and web sources can be out of date.
Treat it as a strong first draft for your own diligence, not as financial, legal or investment
advice.

## Why I built this

As a product manager, I've spent my career deciding what is worth building. The hardest part is
never the idea. It's the evidence: sizing the market, understanding the competition, and being
honest about the economics before committing a team to it. I built VentureForge to make that
diligence fast, sourced and repeatable for anyone with an idea, and to hold it to the bar I'd
hold any product review to: show your evidence, show your math, and be willing to say no.

## Author

**[@manitkshah](https://github.com/manitkshah)**, Principal Product Manager at Oracle ·
[LinkedIn](https://www.linkedin.com/in/manitkshah/)

VentureForge is a personal project, built and maintained independently. It isn't affiliated
with or endorsed by Oracle.

## License

[MIT](LICENSE)
