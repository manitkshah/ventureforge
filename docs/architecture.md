# Architecture

## Overview

```mermaid
flowchart TD
    U[CLI: vforge research] --> P[Pipeline scheduler]
    P -->|wave 1| F[1. Idea Framing]
    F -->|wave 2, parallel| M[2. Market]
    F --> C[3. Competitors]
    F --> D[4. Demand signals]
    M -->|wave 3, parallel| E[5. Unit economics]
    C --> E
    M --> R[6. Risks]
    C --> R
    D --> V
    E --> V[7. Verdict<br/>structured JSON, no web]
    R --> V
    V --> S[8. Strategy & GTM]
    S --> PL[9. Implementation plan]
    PL --> REP[report.md + scorecard.json + stages/]
```

Each box from 1 to 9 is a single streamed request to the Claude Messages API. Every research stage
has Anthropic's server-side `web_search` and `web_fetch` tools, so the search loop runs on
Anthropic's side and VentureForge hosts no tool execution.

## Modules

| Module | Responsibility |
|---|---|
| `stages.py` | The methodology: system prompt, the nine stages (instructions, dependencies, search weight), the verdict JSON schema and scoring weights |
| `pipeline.py` | Dependency-aware scheduler: runs every stage whose inputs are ready in a thread pool, skips dependents of failed stages, enforces `--max-cost`, stops on fatal errors, handles Ctrl-C, reuses finished stages on resume |
| `llm.py` | One stage = one streamed request with adaptive thinking, effort, web tools, prompt caching and server-side refusal fallbacks; resumes `pause_turn`; collects text, sources and usage |
| `report.py` | Assembles the Markdown report (verdict first), writes per-stage files and `scorecard.json`, and loads a saved run for `--resume` |
| `ideate.py` | Ideation: an opportunity scan with web search, then a structured list of scored ideas |
| `evals/checks.py` | Deterministic report checks: coverage, arithmetic, citation density, specificity, actionability |
| `evals/grader.py` | Model grader: rubric scores and a citation audit that fetches sources |
| `evals/benchmark.py` | Runs the 12 benchmark cases (resumable, budget-capped), summarizes, and compares two runs |
| `cli.py` | Typer CLI: `research`, `ideate`, `cost`, `eval`, `stages`, `doctor` |

## Key design choices

- **Context passing.** Each stage receives the original idea, the founder context and the output
  of the stages it depends on, wrapped in tags. Web-searching stages get a short brief of each
  earlier stage; the verdict gets them in full ([D10](decisions.md)). Later stages build on, and can
  challenge, earlier ones.
- **Depth presets** map to per-stage search budgets (4 / 8 / 15 before weighting) and effort
  levels (medium / high / xhigh).
- **Reliability.** SDK retries handle transient errors; stage failures are isolated and reported;
  auth and billing errors stop the run; every finished stage is persisted for `--resume`.
- **Cost accounting.** Usage from every response (uncached input, cache writes, cache reads,
  output, searches) is summed per stage and priced with a small table in `llm.py`, including each
  model's cache-read rate. `scorecard.json` keeps the per-stage numbers and cache hit rate, and
  `vforge cost FOLDER` prints them.

See [decisions.md](decisions.md) for why it's built this way.
