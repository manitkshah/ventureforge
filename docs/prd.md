# VentureForge: Product Requirements

| | |
|---|---|
| **Status** | v0.3, beta |
| **Owner** | [@manitkshah](https://github.com/manitkshah) |
| **Last updated** | December 2026 |

## 1. Problem

Deciding whether a business idea is worth pursuing takes days of scattered work: market reports,
competitor pricing pages, review sites, forums, unit-economics spreadsheets and a plan. Most
people either skip it and build on hope, or ask a general-purpose chatbot and get confident,
unsourced, generic answers that sound like a business plan but aren't evidence.

The cost of getting this wrong is high and asymmetric: months of a founder's time and savings
spent on an idea that a few hours of honest research would have killed or reshaped.

## 2. Who it's for

| Persona | Situation | What they need | What they get today |
|---|---|---|---|
| **The side-project founder** | Has a job, a few ideas, and evenings | A fast, honest "is this worth my weekends?" and the cheapest way to test it | Gut feel, a ChatGPT thread, a friend's opinion |
| **The first-time founder** | About to commit savings or quit a job | Investor-grade diligence on market, competition and economics, plus a plan | Expensive consultants, or templates with no data |
| **The corporate innovator / PM** | Evaluating a new product line or adjacent market | A consistent, comparable screen across many opportunities, with sources | Weeks of analyst time per opportunity |
| **The angel or accelerator reviewer** | Screening many pitches | A quick, skeptical first pass that surfaces the questions to ask | Reading decks that only tell one side |

**Primary persona for v0.x:** the first-time founder. It has the highest stakes and the clearest
"job to be done", and serving it well also serves the others.

## 3. Jobs to be done

1. *When I have an idea I'm excited about, help me find out quickly whether it's actually good,
   so I don't waste months on the wrong thing.*
2. *When the idea is promising, tell me what to do first and how to test the riskiest part
   cheaply, so I can move with confidence.*
3. *When I don't have an idea yet, show me where the real opportunities are in a space I know.*

## 4. Goals and non-goals

**Goals**
- Produce a research report whose claims are **sourced** and whose estimates **show their math**.
- Give a **clear verdict** (GO / GO with conditions / PIVOT / NO-GO) with a transparent scorecard,
  and be willing to say no.
- End in **action**: kill criteria, assumptions to validate with thresholds, and a 30/60/90-day plan.
- Be **cheap enough to run on every idea** (single-digit dollars) and **predictable** in cost.
- Be **easy to adapt**: stages, prompts and scoring weights are plain, editable code.

**Non-goals (for now)**
- Replacing customer conversations. VentureForge tells you who to talk to and what to ask.
- Legal, tax or investment advice.
- A hosted web app with accounts and billing (see [roadmap](roadmap.md)).
- Financial models in spreadsheet form (Markdown tables only, for now).

## 5. Requirements

| # | Requirement | Priority | Status |
|---|---|---|---|
| R1 | Research one idea end to end across market, competitors, demand, economics, risks | P0 | Shipped |
| R2 | Cite sources inline and list every source consulted | P0 | Shipped |
| R3 | Structured verdict with 10 scored dimensions and a weighted 0-100 score | P0 | Shipped |
| R4 | Strategy and implementation plan conditioned on the verdict (pivot if NO-GO) | P0 | Shipped |
| R5 | Founder context (budget, skills, location, goals) changes the analysis | P0 | Shipped |
| R6 | Cost visibility: tokens, searches and estimated cost per run | P0 | Shipped |
| R7 | Hard budget cap per run | P1 | Shipped (v0.2) |
| R8 | Resume a failed or interrupted run without paying for finished stages again | P1 | Shipped (v0.2) |
| R9 | Stop immediately on account and billing errors | P1 | Shipped (v0.2) |
| R10 | Ideation mode: scan a space, generate and pre-screen ideas | P1 | Shipped |
| R11 | Setup check (`doctor`) that spends no tokens | P2 | Shipped (v0.2) |
| R12 | Compare several ideas side by side | P2 | Planned |
| R14 | Measure report quality on a fixed benchmark, with a regression gate | P1 | Shipped (v0.3) |
| R15 | Per-stage cost and cache visibility | P1 | Shipped (v0.3) |
| R13 | Export to PDF / Google Docs / spreadsheet model | P2 | Planned |

## 6. Success metrics

| Type | Metric | Target |
|---|---|---|
| **North star** | Share of runs where the user takes a next step the report recommended (runs a validation test, kills or pivots the idea) | Qualitative for now; measured via user interviews |
| Quality | Report quality score on the evaluation rubric ([evaluation.md](evaluation.md)) | ≥ 4 / 5 average |
| Quality | Share of factual claims with a working, relevant citation | ≥ 90% |
| Reliability | Runs that complete all 9 stages (excluding user billing errors) | ≥ 95% |
| Cost | Median cost of a `standard` run | ≤ $10 |
| Speed | Median time of a `standard` run | ≤ 15 minutes |

## 7. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Hallucinated or stale facts | Web search on every research stage, inline citations, "label estimates" instruction, date-stamped figures, disclaimer |
| Over-optimistic, sycophantic verdicts | Skeptical system prompt, steelman-then-attack framing, explicit NO-GO option, kill criteria |
| Unpredictable cost | Depth presets, per-stage search budgets, `--max-cost` cap, cost printed every run |
| Failed runs waste money | Fail fast on billing errors, `--resume` reuses finished stages |
| Prompt injection from web pages | System prompt treats web content as data; no client-side tools that can act |
| Privacy of unreleased ideas | Runs locally; data goes only to the Anthropic API; documented in [SECURITY.md](../SECURITY.md) |

## 8. Learnings from dogfooding

The first live run ("Fixsmith", an AI home-repair assistant) is the reason v0.2 exists:

- **The first attempt ran out of API credit after 2 of 9 stages** and then attempted two more stages that also
  failed. → Shipped fail-fast on billing errors and `--resume`, so the $2.84 already spent
  isn't wasted. The second attempt ran out after 8 of 9; `--resume` finished the last stage for $0.65
  instead of a ~$16 re-run.
- **Input tokens dominated cost** (558K input vs 24K output for three stages): search results and
  fetched pages are read into context. → Enabled prompt caching and added `--max-cost`. My
  pre-launch estimate of $8-12 per run was too low (see next point), and the README now quotes
  measured numbers.
- **The full run cost $16.89 and took ~28 minutes**, against a target of ≤ $10 and ≤ 15 minutes
  (3.3M input tokens). The cost and speed targets are not yet met. → Prompt caching (v0.2), `--fast`,
  and passing condensed summaries of earlier stages instead of their full text are the next levers
  (see [roadmap](roadmap.md)).
- **The output was worth it**: a PIVOT verdict (39/100) that found a direct competitor launched a year
  earlier, showed paid acquisition can never pay back, and proposed a narrower, testable wedge with a
  $5-8k validation test and hard kill criteria. See the [example report](../examples/README.md).
- **Why it cost $16.89 (found in v0.3).** Only 45K of the run's 3.3M input tokens were cache reads,
  about 1%. Each search iteration re-read the whole prompt (earlier stages plus every search result
  so far) at full price. → v0.3 records cache hit rate per stage to confirm v0.2's caching works on
  these loops, and shrinks what's re-read with condensed hand-offs (~11% fewer input tokens).
- **The first evaluation found a real gap.** Deterministic checks on Fixsmith pass on coverage,
  arithmetic (15 of 15) and actionability, but only 21% of research figures have a citation next
  to them. That's the first prompt experiment for the benchmark.

