# Contributing to VentureForge

Thanks for helping make VentureForge better. Issues, ideas and pull requests are all welcome.

## Setup

```bash
git clone https://github.com/manitkshah/ventureforge.git
cd ventureforge
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

The test suite runs offline against a fake Anthropic client, so you don't need an API key or credits
to contribute code.

## Before you open a pull request

- `ruff check .` and `ruff format .` pass.
- `pytest` passes, and new behavior has a test.
- If you changed a prompt, a schema or an API call, run one live `vforge research --depth quick ...`
  and mention the idea, the cost and what changed in the output in your PR.

## Where things live

| Change | File |
|---|---|
| What a stage researches, or a new stage | `ventureforge/stages.py` |
| Scoring dimensions and weights | `ventureforge/stages.py` (`VERDICT_SCHEMA`, `SCORE_WEIGHTS`) |
| Scheduling, budget, resume | `ventureforge/pipeline.py` |
| Claude API calls | `ventureforge/llm.py` |
| Report layout | `ventureforge/report.py` |
| CLI | `ventureforge/cli.py` |

Product decisions and their reasoning are in [docs/decisions.md](docs/decisions.md); please read the
relevant entry before proposing to reverse one, and add an entry for any significant new decision.

## Code of conduct

Be kind and constructive. This project follows the
[Contributor Covenant](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
