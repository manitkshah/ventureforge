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
| `cli.py` | Typer CLI: `research`, `ideate`, `stages`, `doctor` |

## Key design choices

- **Context passing.** Each stage receives the original idea, the founder context and the full
  output of the stages it depends on, wrapped in tags. Later stages build on, and can challenge,
  earlier ones.
- **Depth presets** map to per-stage search budgets (4 / 8 / 15 before weighting) and effort
  levels (medium / high / xhigh).
- **Reliability.** SDK retries handle transient errors; stage failures are isolated and reported;
  auth and billing errors stop the run; every finished stage is persisted for `--resume`.
- **Cost accounting.** Usage from every response (input, cached input, output, searches) is summed
  and priced with a small table in `llm.py`.

See [decisions.md](decisions.md) for why it's built this way.
