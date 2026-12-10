

https://github.com/user-attachments/assets/2cef86ce-b538-4e1d-80ef-fa00a0e8bdfa

# VentureForge

**Find out if your business idea is worth building before you spend months on it.**

[![CI](https://github.com/manitkshah/ventureforge/actions/workflows/ci.yml/badge.svg)](https://github.com/manitkshah/ventureforge/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%20|%203.11%20|%203.12%20|%203.13-blue)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
![Powered by Claude](https://img.shields.io/badge/powered%20by-Claude-D97757)

VentureForge is an open-source AI research agent that does the diligence a good venture analyst
would do on a business idea. It sizes the market, tears down competitors, looks for demand
signals, models unit economics and maps risks. Then it gives a **GO / PIVOT / NO-GO verdict with
a scorecard**, a go-to-market strategy and a 30/60/90-day plan.

Every claim is meant to be sourced, every estimate shows its math, and the verdict is allowed to be "no".

[![Watch the 2-minute demo](docs/media/demo-poster.jpg)](docs/media/ventureforge-demo.mp4)

## At a glance

| | |
|---|---|
| **Problem** | Validating an idea takes days of scattered research, so most founders skip it or ask a chatbot that returns confident, unsourced answers. |
| **User** | First-time founders about to commit savings or quit a job (primary). Side-project founders, corporate PMs and angel reviewers (secondary). |
| **Solution** | A 9-stage pipeline with live web research that ends in a scored verdict, kill criteria and a plan. |
| **Status** | v0.3 beta. CLI, CI on Python 3.10-3.13, offline test suite, [evaluation harness](docs/evaluation.md). |
| **First real run** | [Fixsmith](examples/README.md): **PIVOT, 39/100**. It found a direct competitor launched a year earlier, showed that paid acquisition never pays back, and proposed a narrower wedge with a $5-8k validation test. |
| **Honest gaps** | The first run cost $16.89 and took ~28 min, against targets of ≤ $10 and ≤ 15 min; v0.3 found why ([below](#what-dogfooding-changed)). The first evaluation found that only 21% of research figures cite a source next to the number. |
| **Demo** | [2-minute video](docs/media/ventureforge-demo.mp4): a real run, the verdict, the evaluation harness and the cost diagnosis |
| **Product docs** | [PRD](docs/prd.md) · [Decision log](docs/decisions.md) · [Evaluation plan](docs/evaluation.md) · [Architecture](docs/architecture.md) · [Roadmap](docs/roadmap.md) |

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
<sub>Illustrative output. **For a real, full report, see [Fixsmith, an AI home-repair assistant](examples/README.md) (verdict: PIVOT, 39/100).**</sub>

## The problem

Most ideas fail for reasons that could have been found up front: the market is too small, a
well-funded competitor already owns it, or customers won't pay enough to cover the cost of
acquiring them. Finding that out normally takes days, so most people skip it. The cost of skipping
it is lopsided: a few hours of honest research against months of a founder's time and savings.

| Persona | What they need | What they use today |
|---|---|---|
| **First-time founder** (primary) | Investor-grade diligence and a plan before committing savings | Expensive consultants, or templates with no data |
| **Side-project founder** | A fast, honest "is this worth my weekends?" | Gut feel, a chatbot thread |
| **Corporate PM / innovator** | A consistent, comparable screen across many opportunities | Weeks of analyst time per opportunity |
| **Angel / accelerator reviewer** | A skeptical first pass that surfaces the questions to ask | Decks that only tell one side |

## Product principles

- **Evidence over eloquence.** Live web research on every research stage, inline citations, and a
  list of every source consulted.
- **Honest by design.** A skeptical analyst persona, an explicit NO-GO option, and kill criteria
  that tell you when to stop.
- **Ends in action.** Assumptions to validate with pass/fail thresholds, the cheapest test for
  each, and a week-by-week plan.
- **Context matters.** Budget, skills and location change the verdict. The same idea can be right
  for one founder and wrong for another.
- **Predictable cost.** Budget caps, cost reporting on every run, and resumable runs, so a failure
  never wastes money.

## What you get

| # | Stage | Output |
|---|---|---|
| 1 | **Idea Framing** | Sharpened hypothesis, beachhead customer, job to be done, why now, riskiest assumptions |
| 2 | **Market Analysis** | TAM / SAM / SOM, top-down *and* bottom-up with the math; growth and trends |
| 3 | **Competitive Landscape** | 8-15 named competitors, pricing table, review mining, white space, incumbent response |
| 4 | **Customer & Demand Signals** | Where customers complain, search and spend signals, personas, interview script |
| 5 | **Business Model & Unit Economics** | Pricing, CAC / LTV / payback, 3-year scenarios, break-even, sensitivity |
| 6 | **Risks & Regulatory** | Compliance requirements, risk register, failed look-alikes and why they failed |
| 7 | **Viability Verdict** | GO / GO with conditions / PIVOT / NO-GO, 10-dimension scorecard, weighted 0-100 score |
| 8 | **Strategy & Go-to-Market** | Positioning, wedge, pricing, top 3 channels, first 100 customers, moat |
| 9 | **Implementation Plan** | Validation sprint, MVP scope and stack, 30/60/90-day plan, budget, KPIs, decision gates |

**Ideation mode** scans a space you know, proposes ideas, pre-screens them, and can pass the best
ones to the full pipeline.

## Scope

**Shipped**
- v0.2: 9-stage pipeline with parallel stages, structured verdict and weighted scorecard; ideation
  mode; cost controls (depth presets, `--max-cost`, prompt caching); fail fast, `--resume`, `vforge doctor`
- v0.3: [evaluation harness](docs/evaluation.md) (`vforge eval`: free offline checks, model
  grading, a 12-case labeled benchmark and a regression gate); condensed hand-offs between stages;
  per-stage cost and cache hit rate (`vforge cost`); corrected cost accounting

**v0.4: publish the numbers, then act on them**

| Item | Why it's in | Done when |
|---|---|---|
| **Run the baseline benchmark** | Three quality rows below still say "not yet measured" | `summary.md` published here; every prompt PR includes a `vforge eval compare` result |
| **Confirm a run ≤ $10** | Fixsmith read only ~1% of its input from cache; v0.2 caching and v0.3 hand-offs should fix most of it | Median `standard` run ≤ $10 on the benchmark |
| **Citation on every figure** | Only 21% of research figures cite next to the number | ≥ 60% cited, ≥ 90% cited or labeled, with no rubric regression |
| **`vforge compare-ideas`**: rank several researched ideas | The real decision is usually "which idea", not "this idea" | Ranked table across 2+ reports, re-weightable |
| **Publish to PyPI** | One-line install widens who can try it | `pipx install ventureforge` works |

**Out of scope**
- Replacing customer conversations. VentureForge tells you who to talk to and what to ask.
- Legal, tax or investment advice, or recommendations on third-party companies.
- A hosted web app with accounts and billing (in [Later](docs/roadmap.md#later)).
- Automated outreach to customers on the user's behalf.

## Success metrics: targets vs. actuals

| Type | Metric | Target | Actual |
|---|---|---|---|
| **North star** | Share of runs where the user takes a next step the report recommended | Tracked through user interviews | Not yet measured |
| Quality | Verdict matches label on the [12-case benchmark](docs/evaluation.md) | ≥ 10 of 12 | Harness ready; baseline run pending |
| Quality | Sampled citations that support their claim (graded) | ≥ 90% | Harness ready; baseline run pending |
| Quality | Average score on the [evaluation rubric](docs/evaluation.md) (graded) | ≥ 4 / 5 | Harness ready; baseline run pending |
| Quality | Required sections present | 100% | **100%** ✅ (Fixsmith) |
| Quality | Arithmetic that recomputes correctly | All | **15 of 15** ✅ (Fixsmith) |
| Quality | Research figures with a citation next to them | Tracked | **21%** ⚠️ (Fixsmith) |
| Reliability | Runs completing all 9 stages, excluding user billing errors | ≥ 95% | 1 of 1 (via `--resume`) |
| Cost | Median cost of a `standard` run | ≤ $10 | **$16.89** ❌ (v0.1, before caching) |
| Speed | Median time of a `standard` run | ≤ 15 min | **~28 min** ❌ (v0.1) |

Actuals are published even when they miss the target. A metric you only report when it's green
isn't a metric.

## Key decisions

Full reasoning and alternatives are in the [decision log](docs/decisions.md).

- **A fixed, staged pipeline instead of a free-roaming agent** (D1). It guarantees coverage and
  predictable cost, and every stage can be inspected and edited. The trade-off is less
  flexibility for unusual ideas.
- **The model writes structured scores; code computes the verdict score** (D3). This keeps verdicts
  consistent and comparable, and lets users re-weight what matters to them.
- **The verdict stage has no web access** (D4). The judgment can only use evidence the reader can see.
- **Fail fast and resume** (D8). This came straight from dogfooding (see below).
- **Brief hand-offs for searching stages, full evidence for the verdict** (D10). Cuts what every
  search iteration re-reads without changing what the judgment rests on.
- **Deterministic checks first, a model grader second** (D11). Free checks run on every report; a
  different model grades, to reduce self-preference.
- **Local CLI before a web app** (D7). It's the fastest path to real usage, with no accounts or hosting, and ideas stay on the user's machine.

## What dogfooding changed

The first live run is the reason v0.2 and v0.3 exist ([details](docs/prd.md#8-learnings-from-dogfooding)):

- **It ran out of API credit after 2 of 9 stages, then tried two more.** → Shipped fail-fast on
  billing errors and `--resume`. A later stop at 8 of 9 cost $0.65 to finish instead of ~$16 to re-run.
- **Input tokens were ~96% of tokens in the first three stages**, because search results and fetched
  pages are read into context.
  → Enabled prompt caching, added `--max-cost`, and set condensed stage summaries as the next lever.
- **My pre-launch cost estimate ($8-12) was wrong.** → The README now quotes only measured numbers.
- **Why it cost $16.89: only ~1% of input came from the cache.** Every search iteration re-read the
  prompt at full price. → v0.3 logs cost and cache hit rate per stage (`vforge cost`), and sends
  short briefs instead of full earlier stages to searching stages (~11% fewer input tokens).
- **"Is it good?" had no answer.** → v0.3 built the evaluation harness. Its first finding: coverage
  and arithmetic pass, but citations often aren't next to the numbers they support.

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

# See where a run's money went, stage by stage
vforge cost reports/2026-12-09-your-idea

# Check a report's quality (free, offline); add --grade for a model-graded rubric and citation audit
vforge eval check reports/2026-12-09-your-idea

# Run the 12-case benchmark, then compare a branch against the baseline
vforge eval benchmark --out evals/runs/baseline
vforge eval compare evals/runs/baseline evals/runs/my-branch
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
| `--handoff condensed\|full` | `condensed` | Searching stages get short briefs of earlier stages (cheaper); the verdict always gets full text |
| `--summary-model` | `claude-sonnet-5-5` | Model that writes the hand-off briefs |
| `--quiet` | off | Hide individual search queries |
| `--no-fallbacks` | fallbacks on | If Claude declines a request, the API retries on a fallback model; this turns that off |

Each run writes a folder containing `report.md` (verdict first, then the evidence, then every
source), `scorecard.json` (verdict, scores, profitability snapshot, usage and cost per stage) and
`stages/` (each stage's raw output, sources and hand-off brief).

## Cost and time

A `standard` run makes 9 research requests, a few small brief-writing requests, and roughly 40-70
web searches. Most of the cost is input tokens: each search iteration re-reads the prompt, earlier
research and every search result so far, so how much of that comes from the prompt cache decides
the bill. `vforge cost FOLDER` shows it stage by stage.

**Measured:** the [Fixsmith example](examples/README.md) took about 28 minutes and cost about
**$17** at `standard` depth on Claude Opus 5.5, on v0.1, before prompt caching was added. Only ~1%
of its input tokens were cache reads. A v0.3 measurement is the next item in [scope](#scope).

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
