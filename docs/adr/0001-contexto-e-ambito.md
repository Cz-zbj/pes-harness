# ADR-0001: Contexto, âmbito e linguagem

- Estado: aceite
- Data: 2026-11-11

## Contexto

O enunciado pede uma harness reutilizável para criar e evoluir projetos de
software com apoio de um agente de desenvolvimento. É deliberadamente aberto,
pelo que temos de definir o nosso contexto. Somos dois estudantes, um a
trabalhar em Windows (WSL2) e outro em macOS (Intel).

## Alternativas consideradas

1. **Harness multi-linguagem** (Python, Java, JS…) — mais geral, mas
   demasiado vasto para o tempo disponível; ficaria superficial.
2. **Harness só para Python, implementada em Python** — ecossistema de
   ferramentas maduro (uv, ruff, mypy, pytest, Copier), linguagem dominada
   pela equipa.
3. **Harness implementada em Go** — binário único, sem dependências de
   runtime, padrão em ferramentas de infraestrutura (Docker, gh). Mas a
   equipa não domina Go.

## Decisão

Opção 2. A `pes-harness` gera e gere **projetos Python pequenos**
(bibliotecas, CLIs, serviços web simples) desenvolvidos por **equipas
pequenas com apoio do Claude Code**.

Fora do âmbito: outras linguagens, deployment em cloud, monorepos.

## Consequências

- (+) Profundidade em vez de largura: cada mecanismo bem feito e explicável.
- (+) Arquitetura baseada em templates permite adicionar outras linguagens.
- (−) O utilizador precisa de uv instalado para usar a ferramenta
  (Go evitaria isto com um binário único).