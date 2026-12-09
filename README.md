# VentureForge

**An AI agent that researches, vets and plans business ideas end to end.**

Give VentureForge a business idea (or just a space you're curious about) and it runs a
multi-stage research pipeline on Claude with live web search: it sizes the market, tears
down competitors, hunts for real demand signals, models unit economics and profitability,
maps risks and regulation, scores the idea like an investment committee, and then writes a
go-to-market strategy and an implementation plan you can start on Monday.

Every claim is meant to be sourced, every estimate shows its math, and the verdict is allowed to be "no".

```
$ vforge research "Subscription meal-prep kits for people on GLP-1 medications" \
    --context "2 founders, $50k savings, Austin TX, one has a nutrition background"

> Idea Framing ...
✓ Idea Framing (48s, 4 searches, 21 sources)
> Market Analysis ...   > Competitive Landscape ...   > Customer & Demand Signals ...
...
╭─ Verdict ───────────────────────────────────────────────╮
│ GO, with conditions  ·  score 68/100  ·  confidence medium │
╰─────────────────────────────────────────────────────────╯
Report: reports/2026-12-09-subscription-meal-prep-kits-for-people-on-glp-1/report.md
```
_(Illustrative output.)_

## What it does

| # | Stage | What you get |
|---|---|---|
| 1 | **Idea Framing** | Sharpened hypothesis, beachhead customer, job-to-be-done, why now, riskiest assumptions |
| 2 | **Market Analysis** | TAM / SAM / SOM top-down *and* bottom-up with the math, growth, trends |
| 3 | **Competitive Landscape** | 8-15 named competitors, pricing table, review mining, white space, incumbent response |
| 4 | **Customer & Demand Signals** | Where customers complain, search and spend signals, personas, discovery interview script |
| 5 | **Business Model & Unit Economics** | Pricing, CAC/LTV/payback, 3-year conservative/base/optimistic P&L, break-even, sensitivity |
| 6 | **Risks & Regulatory** | Legal/compliance requirements, risk register, failed look-alikes and why |
| 7 | **Viability Verdict** | GO / GO with conditions / PIVOT / NO-GO, 10-dimension scorecard, weighted 0-100 score, kill criteria, assumptions to test |
| 8 | **Strategy & Go-to-Market** | Positioning, wedge, pricing, top 3 channels, first-100-customers playbook, moat |
| 9 | **Implementation Plan** | Validation sprint, MVP scope and stack, setup checklist, 30/60/90-day plan, budget, KPIs, decision gates |

Stages 2-4 run in parallel, then 5-6, then the verdict, strategy and plan. Each stage
receives the research from the stages it depends on.

There is also an **ideation mode** that scans a space for opportunities, proposes ideas,
pre-screens them, and can hand the best ones straight to the full pipeline.

## Install

Requires Python 3.10+.

```bash
git clone https://github.com/manitkshah/ventureforge.git
cd ventureforge
python -m venv .venv && source .venv/bin/activate
pip install -e .
```

### Connect to Claude

VentureForge uses the [Claude API](https://platform.claude.com) (a Claude Console account, which is separate from a claude.ai subscription).

```bash
ant auth login                 # browser sign-in, no key to copy
# or
export ANTHROPIC_API_KEY=sk-ant-...
```

## Usage

### Research one idea

```bash
vforge research "AI bookkeeping for independent restaurants"
```

Add founder context. It changes the verdict, because the same idea can be great for one
founder and wrong for another:

```bash
vforge research "AI bookkeeping for independent restaurants" \
  --context "Solo technical founder, $15k budget, based in Toronto, wants profitability within 12 months"
```

Longer ideas or context can come from files: `--idea-file idea.md --context-file me.md`.

### Generate ideas, then research the best

```bash
vforge ideate "B2B software for veterinary clinics" -n 8 --context "ex-vet tech, can code" --research-top 1
```

### Options

| Option | Default | Notes |
|---|---|---|
| `--depth quick\|standard\|deep` | `standard` | Web searches per stage (4 / 8 / 15) and Claude's effort level (medium / high / xhigh) |
| `--model` | `claude-opus-5-5` | Any Claude model ID, e.g. `claude-sonnet-5-5` for a cheaper run |
| `--effort` | by depth | Override: `low`, `medium`, `high`, `xhigh`, `max` |
| `--out` | `reports/` | Where reports are written |
| `--resume FOLDER` | | Finish an incomplete run, reusing its completed stages |
| `--no-fallbacks` | fallbacks on | If Claude declines a request, the API retries it on a fallback model; this turns that off |

`vforge stages` prints the pipeline.

### Resume an incomplete run

If a run stops partway (for example your API credit runs out), VentureForge stops starting
new stages as soon as it sees an account or billing error, saves what finished, and prints
the command to finish it. Resuming reuses the completed stages and only runs the rest:

```bash
vforge research --resume reports/2026-12-09-ai-bookkeeping-for-independent-restaurants
```

You can pass a new `--context` when resuming; it applies to the stages that still need to run.

### Output

Each run writes a folder like `reports/2026-12-09-ai-bookkeeping-for-independent-restaurants/`:

- `report.md`: the full report, verdict first, with a contents list and every source consulted
- `scorecard.json`: verdict, scores, profitability snapshot, token usage and estimated cost
- `stages/`: each stage's raw output and the sources it found, which `--resume` reuses

## Cost and time

A `standard` run on Claude Opus 5.5 makes 8 Claude requests and roughly 50-70 web searches.
Most of the cost is input tokens: search results and fetched pages are read into context.
Expect around 10-15 minutes and roughly $8-12 per idea (two stages of a real run cost about
$2.80); `quick` is cheaper and faster,
`deep` is more thorough and costs more. The CLI prints the actual token usage and an
estimated cost at the end of each run. Check current prices at
[anthropic.com/pricing](https://www.anthropic.com/pricing).

## How it works

- `ventureforge/stages.py`: the pipeline. Each stage has its instructions, dependencies and
  search budget. Edit the prompts here to change what the agent investigates.
- `ventureforge/pipeline.py`: runs stages in dependency order, in parallel where possible,
  and computes the weighted score.
- `ventureforge/llm.py`: one streamed Messages API request per stage, with Anthropic's
  server-side `web_search` and `web_fetch` tools, adaptive thinking, and structured JSON
  output for the verdict. Anthropic runs the search tools, so there's no tool loop to host.
- `ventureforge/report.py`: assembles the Markdown report and JSON scorecard.
- `ventureforge/ideate.py`: the ideation mode.

Customize the scoring weights in `SCORE_WEIGHTS` (`stages.py`), or add a stage by appending
a `Stage(...)` with its dependencies.

## Development

```bash
pip install -e ".[dev]"
pytest
```

Tests run offline against a fake client.

## Disclaimer

VentureForge produces AI-generated research. It can be wrong, and web sources can be
outdated. Treat its output as a strong first draft for your own due diligence, not as
financial, legal or investment advice.

## License

MIT
