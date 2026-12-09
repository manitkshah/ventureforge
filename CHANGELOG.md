# Changelog

All notable changes to VentureForge. This project follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- `--fast` uses Claude fast mode (Opus 5.5) for up to ~2.5x faster output at 2x token price; cost estimates account for it.
- README author links.
- `examples/fixsmith/`: a real, full report from the first dogfooding run (PIVOT, 39/100).

### Fixed
- Resumed runs report total usage and cost across sessions; `--max-cost` applies to the current session.
- Reports list inline citation links under "Sources consulted", so runs saved before v0.2 keep their source list.

### Changed
- README cost and time guidance now uses measured numbers (~$17, ~28 minutes for a standard run).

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
