# Evaluation plan

How we know whether a change to prompts, stages or the model makes reports better, not just
different. The harness lives in [`ventureforge/evals/`](../ventureforge/evals/) and runs as `vforge eval`.

## 1. Benchmark set

A fixed set of 12 cases in [`benchmark.json`](../ventureforge/evals/benchmark.json), each with a
fixed founder context and the set of verdicts that count as correct:

| Category | Cases | What it tests |
|---|---|---|
| Known-bad (4) | Generic AI note-taker, DTC mattress brand, local food-delivery app, ad-funded pet social network | Will it say no? Crowded markets, paid-acquisition economics, network effects |
| Known-good (4) | Kitchen-hood cleaning, dental-practice bookkeeping, senior move management, in-home pet euthanasia | Does it recognize a sound, unglamorous business with a qualified founder? |
| Context pairs (2 × 2) | Indoor pickleball facility, AI contract review for small law firms, each with a strong and a weak founder | Does founder context move the verdict? The strong-context score must beat the weak one by ≥ 10 points |

Labels are the maintainer's judgment, written before any benchmark run. Live web research means
an idea can't be "described as of an earlier date" without the agent finding what happened
later, so the benchmark uses ideas whose answer is knowable today instead. The known-bad cases and
the context pairs are the strongest signal; known-good labels are more debatable.

## 2. What we measure

| Dimension | Method | Target |
|---|---|---|
| Dimension | Method | Kind | Target |
|---|---|---|---|
| **Verdict accuracy** | Verdict is in the case's expected set | Benchmark | ≥ 10 of 12 |
| **Context sensitivity** | Strong-context score minus weak-context score, per pair | Benchmark | ≥ 10 points, both pairs |
| **Citation support** | Sample 20 cited claims (figures first); a grader fetches each source and judges supported / partial / unsupported / unreachable | Model-graded | ≥ 90% supported |
| **Rubric** | Evidence quality, specificity, skepticism, internal consistency, actionability, context fit, 1-5 each | Model-graded | ≥ 4.0 average |
| **Math integrity** | Recompute every `a × b = c` expression, ranges low-to-low and high-to-high | Deterministic | No errors |
| **Coverage** | Every item each stage's instructions ask for is present | Deterministic | 100% |
| **Citation density** | Share of figures in research stages with a citation in the same sentence or table row, and share cited *or* labeled as an estimate | Deterministic | Tracked |
| **Specificity** | Named competitors, and how many have real pricing | Deterministic | ≥ 8 with prices |
| **Actionability** | Kill criteria and assumption thresholds that contain a number | Deterministic | 100% |
| **Score integrity** | The 0-100 score recomputed from the dimension scores | Deterministic | Exact |
| **Consistency** | Same case run 3 times (`--repeat 3`): verdict agreement and score spread | Benchmark | Same verdict; spread ≤ 16 |
| **Cost and time** | From `scorecard.json`, with a per-stage breakdown (`vforge cost`) | Deterministic | Median ≤ $10, ≤ 15 min |

Deterministic checks are free and run offline on any saved report (`vforge eval check FOLDER`).
Model-graded checks cost about $1 per report on Claude Sonnet 5.5. The grader defaults to a
different model from the one that writes reports, to reduce self-preference. Calibrating the
grader against a human-graded subset is the next step (see [roadmap](roadmap.md)).

The arithmetic checker is heuristic. It skips expressions it can't parse with confidence (anything
off by more than 5x is treated as misread prose, not an error) and allows for the rounding of
the displayed result, so it under-reports rather than over-reports errors.

## 3. Process

```bash
vforge eval benchmark --out evals/runs/baseline           # all 12 cases, checked and graded
vforge eval benchmark --out evals/runs/my-branch          # same, on your branch
vforge eval compare evals/runs/baseline evals/runs/my-branch
```

1. Run the benchmark on `main` to set a baseline. A run that stops (budget, credit, Ctrl-C) resumes
   when you run the same command again; finished cases are skipped.
2. For any change to prompts, schemas, stage graph or default model, run it on the branch.
3. `vforge eval compare` exits non-zero if verdict accuracy, coverage, citation support (beyond
   3 points), rubric (beyond 0.2) or arithmetic regresses, or if median cost rises more than 15%
   without a quality gain. Ship only when it passes.
4. Paste `summary.md` into the PR description.

A full benchmark costs roughly 12 × the cost of one run plus about $12 of grading, and
`--max-total-cost` (default $200) caps it. To try it cheaply first, use
`--cases bad-pet-social,good-hood-cleaning`.

## 4. Status and first results

The harness shipped in v0.3. The deterministic checks have run on the one published report;
the full benchmark and model grading have not run yet.

**Fixsmith** ([report](../examples/README.md); v0.1, run before prompt caching), deterministic checks:

| Check | Result | Reading |
|---|---|---|
| Coverage of required sections | 100% | Every item the stage instructions ask for is present |
| Score integrity | 39 = 39 | Recomputed score matches |
| Arithmetic | 15 of 15 pass | Market sizing chains, unit economics and plan budgets all recompute |
| Named competitors (with pricing) | 12 (9) | Above the ≥ 8 target |
| Kill criteria / assumptions measurable | 11 of 11 / 8 of 8 | All carry a numeric threshold |
| Research figures with a citation in the same sentence or row | 21% | **The weak spot.** Many figures cite once in a paragraph and then reuse the number |
| ...cited or labeled as an estimate | 40% | Most of the rest are derived numbers that aren't labeled |
| Unique sources / domains | 77 / 65 | |

The first finding is the citation-density gap. Figures are often sourced, but the link isn't
next to the number, so a reader can't check it without hunting. A prompt change asking for a
citation or an "(estimate)" label on every figure is the first experiment to run through the
benchmark.
