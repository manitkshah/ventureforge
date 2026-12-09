# Roadmap

Organized by **Now / Next / Later** rather than dates. Priorities are driven by the
[success metrics](prd.md#6-success-metrics) and by what real runs reveal.

## Now (v0.2, shipped)
- 9-stage research pipeline with parallel execution
- Structured verdict, weighted scorecard, kill criteria, assumptions to validate
- Strategy and 30/60/90-day implementation plan conditioned on the verdict
- Ideation mode with optional hand-off to full research
- Cost controls: depth presets, `--max-cost`, prompt caching, cost reporting
- Reliability: fail fast on billing/auth errors, `--resume`, safe Ctrl-C
- `vforge doctor`, CI on Python 3.10-3.13, offline test suite

## Next
| Item | Why |
|---|---|
| **Cut cost per run toward ≤ $10**: pass condensed summaries of earlier stages to later ones, and measure prompt caching savings | The first full run cost $16.89 with 3.3M input tokens |
| **Evaluation harness** (see [evaluation.md](evaluation.md)) with a fixed set of benchmark ideas | Make prompt and model changes measurable instead of anecdotal |
| **`vforge compare`**: rank several researched ideas side by side | The real decision is usually "which idea", not "this idea" |
| **Spreadsheet export** of the unit-economics model (CSV/XLSX) | Founders want to change assumptions and see the numbers move |
| **Re-run one stage** with extra guidance (`--redo competitors --note "focus on EU"`) | Cheap iteration on the part that matters |
| **Publish to PyPI** (`pipx install ventureforge`) | One-line install |

## Later
| Item | Why |
|---|---|
| Hosted web app with shareable reports | Reach non-technical founders; share with co-founders and investors |
| Live validation helpers: landing-page copy, ad test plan, interview scheduler | Close the loop from "assumptions to validate" to running the tests |
| Watch mode: re-check competitors and market signals monthly for a saved idea | Ideas and markets change; keep the verdict current |
| Industry packs (SaaS, consumer hardware, marketplaces, local services) | Stage instructions and benchmarks tuned per business type |
| Team features for accelerators and corporate innovation groups | Consistent screening across many opportunities |

## Not planned
- Automated outreach to potential customers on the user's behalf.
- Investment recommendations on third-party companies.
