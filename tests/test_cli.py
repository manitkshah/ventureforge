"""CLI behavior that doesn't need the API."""

from typer.testing import CliRunner

from ventureforge.cli import app

runner = CliRunner()


def test_version():
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0 and "VentureForge" in result.output


def test_stages_lists_pipeline():
    result = runner.invoke(app, ["stages"])
    assert result.exit_code == 0 and "Viability Verdict" in result.output


def test_rejects_bad_depth_and_effort():
    assert runner.invoke(app, ["research", "x", "--depth", "huge"]).exit_code == 2
    assert runner.invoke(app, ["research", "x", "--effort", "extreme"]).exit_code == 2
    assert runner.invoke(app, ["research", "x", "--max-cost", "0"]).exit_code == 2


def test_requires_credentials(monkeypatch, tmp_path):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.delenv("ANTHROPIC_AUTH_TOKEN", raising=False)
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    result = runner.invoke(app, ["research", "an idea"])
    assert result.exit_code == 2 and "credentials" in result.output


def test_requires_an_idea(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test")
    result = runner.invoke(app, ["research"])
    assert result.exit_code == 2


def test_fast_requires_supported_model():
    assert runner.invoke(app, ["research", "x", "--fast", "--model", "claude-haiku-5-5"]).exit_code == 2
