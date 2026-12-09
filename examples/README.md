# Example reports

Real, unedited VentureForge output, so you can judge the quality before spending anything.

## Fixsmith: an AI home-repair assistant

**Verdict: PIVOT · 39/100 · confidence medium** · [Read the full report](fixsmith/report.md)

> **The idea** ([idea.md](fixsmith/idea.md)): upload photos of a broken appliance or item, get a
> diagnosis and a guided repair, find original, compatible or second-hand parts, and get a 3D-printed
> part made when nothing exists.

**What VentureForge found**
- The broad version of the idea already exists: iFixit launched FixBot a year earlier, with a free
  tier, an $8.99/mo plan and an enterprise API.
- Paid acquisition never pays back (LTV:CAC 0.1-0.38); only SEO, repair creators and landlords work.
- Households hit an appliance failure only every few years, so consumer lifetime value is ~$15-18.
- **Recommended pivot:** a technician-verified, right-part-first-time service for out-of-warranty
  washers, dishwashers and dryers, sold as a $14.99 one-off "Fix Pass" plus a $29/mo landlord plan.
- **Before building anything:** a $5-8k, 50-case concierge test with hard kill criteria (first part
  right less than 70% of the time, fewer than 5% of starters paying, no distributor at 18%+ margin).

| | |
|---|---|
| Depth / model | `standard` / Claude Opus 5.5 |
| Research | 9 stages, 44 web searches, ~260 cited links |
| Time | ~28 minutes (24 min + a 4 min resume) |
| Cost | ~$16.89 |

**How this run went.** It was the project's first real dogfooding run. It ran out of API credit
twice: the first attempt stopped after 2 stages, and the second after 8 of 9. That led directly
to v0.2's fail-fast on billing errors and `--resume`, which finished the missing stage for
$0.65 instead of re-running all of it for ~$16. See the [PRD's dogfooding notes](../docs/prd.md#8-learnings-from-dogfooding).
The run was produced with v0.1, before prompt caching was added, and the report was rebuilt with
the current report generator. No founder context was given, so `founder_fit` is scored as unknown.

Files: [`report.md`](fixsmith/report.md) · [`scorecard.json`](fixsmith/scorecard.json) · [`stages/`](fixsmith/stages/)
