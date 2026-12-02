import json
from pathlib import Path

from typer.testing import CliRunner

from pes_harness.cli import app

runner = CliRunner()


def criar(nome: str, destino: Path):
    return runner.invoke(app, ["new", nome, "--destino", str(destino), "--defaults"])


def test_new_inclui_agents_md(tmp_path):
    criar("meu-projeto", tmp_path)
    agents = (tmp_path / "meu-projeto" / "AGENTS.md").read_text(encoding="utf-8")

    assert "meu-projeto" in agents
    assert "src/meu_projeto/" in agents
    assert "uv run pytest" in agents


def test_new_inclui_claude_md(tmp_path):
    criar("demo", tmp_path)
    claude = (tmp_path / "demo" / "CLAUDE.md").read_text(encoding="utf-8")

    assert "@AGENTS.md" in claude


def test_new_inclui_hooks_do_claude(tmp_path):
    criar("demo", tmp_path)
    settings_path = tmp_path / "demo" / ".claude" / "settings.json"
    settings = json.loads(settings_path.read_text(encoding="utf-8"))

    assert "PostToolUse" in settings["hooks"]
    assert "Bash(rm -rf:*)" in settings["permissions"]["deny"]
