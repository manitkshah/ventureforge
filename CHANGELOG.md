# Changelog

All notable changes to VentureForge. This project follows [Semantic Versioning](https://semver.org/).

## [0.3.0] - 2026-12-10

Make quality measurable and cost visible.

### Added
- Evaluation harness (`vforge eval`): `check` runs free, offline checks on any report (coverage,
  arithmetic, citation density, competitor pricing, measurable kill criteria, score integrity);
  `--grade` adds a model-graded rubric and a citation audit that fetches sources; `benchmark` runs
  12 labeled cases (resumable, `--max-total-cost`, `--repeat` for consistency) and writes
  `summary.md`; `compare` is a regression gate that exits 1 on a quality drop or an unearned cost rise.
- Condensed hand-offs (`--handoff condensed`, the default): web-searching stages get short briefs of
  earlier stages, written by `--summary-model` (Claude Sonnet 5.5). The verdict still gets full text.
- Per-stage usage, cache hit rate and wall time in `scorecard.json`, and `vforge cost FOLDER`.
- First evaluation results for the Fixsmith example in `docs/evaluation.md`.
- `--fast` uses Claude fast mode (Opus 5.5) for up to ~2.5x faster output at 2x token price; cost estimates account for it.
- `examples/fixsmith/`: a real, full report from the first dogfooding run (PIVOT, 39/100).

### Fixed
- Cost estimates now price cache writes at 1.25x input and use each model's cache-read rate
  (0.05x on Opus 5.5, 0.1x on most others). The run summary shows the cache hit rate.
- Resumed runs report total usage and cost across sessions; `--max-cost` applies to the current session.
- Reports list inline citation links under "Sources consulted", so runs saved before v0.2 keep their source list.

### Changed
- README restructured around the product case: scope, targets vs. actuals, key decisions.
- README cost and time guidance uses measured numbers.

## [0.2.0] - 2026-12-09

Production hardening, driven by the first live run.

### Added
- `--max-cost` budget cap per run (default $25, env `VENTUREFORGE_MAX_COST`); stops cleanly and is resumable.
- `--resume FOLDER` finishes an incomplete run, reusing finished stages and their sources.
- `vforge doctor` checks Python, credentials and model access without spending tokens.
- `--quiet`, `--version`, and `VENTUREFORGE_MODEL` env var.
- CI (lint plus tests on Python 3.10-3.13), issue and PR templates, SECURITY and CONTRIBUTING guides.
- Product docs: PRD, decision log, roadmap, evaluation plan, architecture.

### Changed
- Runs stop starting new stages on authentication or billing errors instead of failing each stage in turn.
- Ctrl-C saves finished stages and prints the resume command.
- Prompt caching is enabled on every request to reduce input-token cost.
- The system prompt now tells the model to treat web content as data, not instructions.
- Exit code is 1 when a run is incomplete, 2 for usage errors.

## [0.1.0] - 2026-12-09

### Added
- Nine-stage research pipeline: framing, market, competitors, demand, unit economics, risks,
  verdict, strategy, implementation plan.
- Structured verdict with a weighted 0-100 score.
- Ideation mode with `--research-top`.
- Markdown report, per-stage files and `scorecard.json`.
