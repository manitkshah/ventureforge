# Evaluation plan

How we know whether a change to prompts, stages or the model makes reports better, not just
different.

## 1. Benchmark set

A fixed set of 12 ideas, chosen to cover different outcomes and business types:

| Category | Examples of what's included |
|---|---|
| Known-good | Ideas resembling businesses that later succeeded (described as of an earlier date) |
| Known-bad | Ideas resembling well-documented failures (crowded market, broken unit economics, regulatory wall) |
| Ambiguous | Plausible ideas where the right answer depends on founder context |
| Business types | B2B SaaS, consumer app, marketplace, physical product, local service, regulated (health/fintech) |

Each benchmark idea is run with a fixed founder context and at `standard` depth.

## 2. What we measure

| Dimension | Method | Target |
|---|---|---|
| **Verdict accuracy** | Verdict agrees with the label on known-good / known-bad ideas | ≥ 10 of 12 directionally correct |
| **Citation integrity** | Sample 20 cited claims per report; check the link works and supports the claim | ≥ 90% supported |
| **Math integrity** | Recompute TAM/SAM/SOM and unit-economics tables from stated assumptions | No arithmetic errors |
| **Coverage** | Each required section present and substantive (checklist from stage instructions) | 100% |
| **Specificity** | Named competitors with real pricing; no generic advice | ≥ 8 named competitors with prices |
| **Actionability** | Kill criteria and assumptions have measurable thresholds | 100% measurable |
| **Consistency** | Same idea run 3 times: verdict and score variance | Same verdict; score within ±8 |
| **Cost and time** | From `scorecard.json` | Median ≤ $10, ≤ 15 min |

Qualitative dimensions are graded 1-5 by a rubric, using a model grader calibrated against human
grades on a subset, so grading is cheap enough to run on every prompt change.

## 3. Process

1. Run the benchmark on `main` to set a baseline.
2. For any change to prompts, schemas, stage graph or default model, run the benchmark on the
   branch and compare against the baseline.
3. Ship only if no quality dimension regresses beyond noise and cost doesn't rise more than 15%
   without a matching quality gain.
4. Record the result in the PR description.

## 4. Status

The offline test suite (`pytest`) covers orchestration, resume, budget and reporting logic. The
benchmark harness above is the top item on the [roadmap](roadmap.md#next).
