# AGENTS.md — instruções para agentes de IA

Este repositório é a **pes-harness**: uma ferramenta de linha de comandos que
gera projetos Python a partir de um template Copier.

## Estrutura

- `src/pes_harness/cli.py` — comandos da CLI (Typer)
- `src/pes_harness/templates/python/` — template Copier
  - `copier.yml` — perguntas do template
  - `template/` — ficheiros copiados para o novo projeto (`.jinja` = com variáveis)
- `tests/` — testes da harness (não confundir com `template/tests/`)
- `docs/adr/` — decisões de arquitetura

## Comandos

| Objetivo | Comando |
| --- | --- |
| Instalar dependências | `uv sync` |
| Correr os testes | `uv run pytest` |
| Formatar | `uv run ruff format .` |
| Análise estática | `uv run ruff check .` |
| Gerar um projeto de teste | `uv run pes-harness new demo --destino /tmp --defaults` |

## Regras

1. Antes de terminar, corre `uv run ruff format .`, `uv run ruff check .`
   e `uv run pytest`; os três têm de passar.
2. Alterações ao template precisam de um teste em `tests/` que verifique o
   projeto gerado.
3. Trabalha num branch e abre um Pull Request; nunca faças push para `main`.
4. Commits em Conventional Commits (ver `CONTRIBUTING.md`).
5. Decisões técnicas novas são registadas num ADR em `docs/adr/`.