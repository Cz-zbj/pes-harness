# Arquitetura

A pes-harness tem duas partes: uma **CLI** que gera projetos e um **template**
com tudo o que esses projetos recebem.

## Visão geral

```mermaid
flowchart LR
    U[Programador ou agente] -->|pes-harness new| CLI[cli.py - Typer]
    CLI -->|run_copy| C[Copier]
    T[templates/python/<br>copier.yml + template/] --> C
    C --> P[Projeto gerado]
```

1. `src/pes_harness/cli.py` define os comandos com Typer (`new`, `--version`).
2. O comando `new` valida o destino e chama `copier.run_copy`.
3. O Copier lê as perguntas em `copier.yml`, substitui as variáveis
   `{{ ... }}` nos ficheiros `.jinja` e copia o resto sem alterações.
4. O template está dentro do pacote, por isso é distribuído com a ferramenta.

## Estrutura do repositório

```
pes-harness/
├── src/pes_harness/
│   ├── cli.py                  # comandos
│   └── templates/python/
│       ├── copier.yml          # perguntas do template
│       └── template/           # ficheiros do projeto gerado
├── tests/                      # testes da harness
├── docs/adr/                   # decisões técnicas
├── .github/workflows/ci.yml    # CI da harness
├── AGENTS.md, CLAUDE.md        # instruções para agentes
└── pyproject.toml, uv.lock     # dependências
```

## Ciclo de desenvolvimento num projeto gerado

```mermaid
flowchart TD
    A[Agente lê AGENTS.md] --> B[Altera código no Dev Container]
    B --> C[Hook: ruff format + check]
    C --> D[uv run pytest]
    D -->|falha| B
    D -->|passa| E[Branch + Pull Request]
    E --> F[CI: ruff + pytest]
    F --> G[Revisão humana]
    G --> H[Merge em main]
```

Cada camada apanha erros mais cedo (editor, hook, testes locais, CI) e a
revisão humana é sempre o último passo antes de `main`.

## CI da harness

O workflow `.github/workflows/ci.yml` tem dois jobs:

| Job | O que faz |
| --- | --- |
| `qualidade` | `uv sync --locked`, `ruff check`, `ruff format --check`, `pytest` |
| `docker` | gera um projeto com `pes-harness new`, constrói a imagem Docker e corre os testes dentro do contentor (teste ponta a ponta) |

## Decisões

As razões de cada escolha estão nos ADR em [`docs/adr/`](adr/):
contexto e linguagem (0001), Git (0002), Typer + Copier (0003),
ruff e CI (0004), Docker (0005), ruff e CI no template (0006),
agentes de IA (0007).