# pes-harness

Harness reutilizável para projetos Python desenvolvidos com apoio de
agentes de IA (ex.: Claude Code).

> Estado: em desenvolvimento (Prática de Engenharia de Software, FCUL 2026/27)

## Objetivo

Com um único comando, gerar um projeto Python que já inclui:
ambiente isolado (Docker), gestão de dependências, testes, análise estática,
integração contínua e instruções para agentes de IA.

## Requisitos

- [uv](https://docs.astral.sh/uv/) (instala e gere o Python automaticamente)
- Docker
- Git
- Windows: usar WSL2 (Ubuntu)

## Instalação (desenvolvimento)

```bash
git clone https://github.com/Cz-zbj/pes-harness.git
cd pes-harness
uv sync
uv run pytest
```

## Documentação

- [Como contribuir](CONTRIBUTING.md)
- [Decisões de arquitetura (ADR)](docs/adr/)

## Autores

- Cristiano Zhou
- Sofia Ye