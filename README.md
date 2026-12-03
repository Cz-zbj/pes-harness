# pes-harness

Harness reutilizável para criar e evoluir projetos Python desenvolvidos com
apoio de agentes de IA (Claude Code, Codex, Cursor, OpenCode, ...).

Com um único comando, gera um projeto que já inclui ambiente isolado,
gestão de dependências, testes, análise estática, integração contínua e
instruções para agentes.

> Projeto da unidade curricular Prática de Engenharia de Software (FCUL, 2026/27).

## Autores

| Nome | Número |
| --- | --- |
| Cristiano Zhou | fc65681 |
| Sofia Ye | fc65637 |

## Requisitos

- [uv](https://docs.astral.sh/uv/) — instala e gere o Python automaticamente
- Git
- Docker (opcional, para o ambiente isolado)
- Windows: usar WSL2 (Ubuntu)

## Instalação

```bash
git clone https://github.com/Cz-zbj/pes-harness.git
cd pes-harness
uv sync
```

## Utilização

```bash
uv run pes-harness --help
uv run pes-harness --version
uv run pes-harness new meu-projeto --destino ~/projetos
```

O Copier pergunta a descrição, o autor e a versão do Python.
Para usar os valores por omissão sem perguntas (útil em CI e para agentes):

```bash
uv run pes-harness new meu-projeto --destino ~/projetos --defaults
```

Depois de gerado:

```bash
cd ~/projetos/meu-projeto
git init
uv sync
uv run pytest
```

## O que o projeto gerado inclui

| Ficheiro / pasta | Para quê |
| --- | --- |
| `pyproject.toml`, `.python-version` | dependências, versão do Python, regras do ruff |
| `src/<pacote>/`, `tests/` | código e testes (pytest) |
| `.gitignore` | ficheiros que não entram no Git |
| `Dockerfile`, `.dockerignore` | contentor reprodutível |
| `.devcontainer/devcontainer.json` | desenvolver dentro do contentor (VS Code / Codespaces) |
| `.github/workflows/ci.yml` | CI: ruff check, ruff format, pytest |
| `AGENTS.md`, `CLAUDE.md` | instruções para agentes de IA |
| `.claude/settings.json` | hooks (ruff após cada edição) e comandos proibidos |
| `.copier-answers.yml` | respostas usadas, para `copier update` |

## Desenvolvimento da harness

```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

Seguimos GitHub Flow: cada funcionalidade foi desenvolvida num branch e
integrada por Pull Request com revisão e CI. Os branches foram apagados
depois do merge; o seu histórico está preservado nos merge commits do `main`.
Regras de contribuição em [CONTRIBUTING.md](CONTRIBUTING.md).

## Documentação

- [Arquitetura](docs/arquitetura.md)
- [Limitações](docs/limitacoes.md)
- [Decisões técnicas (ADR)](docs/adr/)
- [Instruções para agentes](AGENTS.md)