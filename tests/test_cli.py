import json
from pathlib import Path

from typer.testing import CliRunner

from pes_harness.cli import app

runner = CliRunner()


def criar(nome: str, destino: Path):
    return runner.invoke(app, ["new", nome, "--destino", str(destino), "--defaults"])


def test_version():
    resultado = runner.invoke(app, ["--version"])
    assert resultado.exit_code == 0
    assert "pes-harness" in resultado.output


def test_new_cria_estrutura(tmp_path):
    resultado = criar("demo", tmp_path)
    assert resultado.exit_code == 0, resultado.output

    projeto = tmp_path / "demo"
    assert (projeto / "pyproject.toml").is_file()
    assert (projeto / "README.md").is_file()
    assert (projeto / ".gitignore").is_file()
    assert (projeto / ".copier-answers.yml").is_file()
    assert (projeto / "src" / "demo" / "__init__.py").is_file()
    assert (projeto / "tests" / "test_smoke.py").is_file()


def test_new_substitui_nome(tmp_path):
    criar("meu-projeto", tmp_path)
    projeto = tmp_path / "meu-projeto"

    pyproject = (projeto / "pyproject.toml").read_text(encoding="utf-8")
    assert 'name = "meu-projeto"' in pyproject
    assert (projeto / "src" / "meu_projeto" / "__init__.py").is_file()


def test_new_inclui_sandbox(tmp_path):
    criar("demo", tmp_path)
    projeto = tmp_path / "demo"

    dockerfile = (projeto / "Dockerfile").read_text(encoding="utf-8")
    assert "FROM python:3.12-slim" in dockerfile
    assert (projeto / ".dockerignore").is_file()

    devcontainer_path = projeto / ".devcontainer" / "devcontainer.json"
    devcontainer = json.loads(devcontainer_path.read_text(encoding="utf-8"))
    assert devcontainer["name"] == "demo"


def test_new_falha_se_pasta_existe(tmp_path):
    (tmp_path / "demo").mkdir()
    resultado = criar("demo", tmp_path)
    assert resultado.exit_code == 1
