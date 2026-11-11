# ADR-0003: Geração de projetos com Typer + Copier

- Estado: aceite
- Data: 2026-11-11

## Contexto

A harness tem de configurar novos projetos e apoiar a sua evolução. Precisamos
de uma CLI e de um mecanismo de templates.

## Alternativas consideradas

1. **Script próprio que copia ficheiros** — sem dependências, mas teríamos de
   reimplementar substituição de variáveis, validação e atualização.
2. **Cookiecutter** — muito usado, mas só gera projetos; não atualiza
   projetos já criados quando o template muda.
3. **Copier** — gera projetos e guarda as respostas em `.copier-answers.yml`,
   o que permite `copier update` para aplicar melhorias do template a
   projetos existentes.

Para a CLI: `argparse` (biblioteca padrão, mais verboso) ou **Typer**
(baseado em type hints, gera `--help` automaticamente, fácil de testar com
`CliRunner`).

## Decisão

Typer para a CLI e Copier para os templates. O template fica dentro do pacote
(`src/pes_harness/templates/python/`) para ser distribuído com a ferramenta.

## Consequências

- (+) Suporta a criação **e a evolução** de projetos, como pede o enunciado.
- (+) Comandos testáveis automaticamente (`tests/test_cli.py`).
- (+) A opção `--defaults` permite usar a CLI sem interação (testes, CI,
  agentes de IA).
- (−) Duas dependências externas.
- (−) O `.copier-answers.yml` guarda o caminho absoluto do template
  (`_src_path`). Atualizar um projeto noutra máquina exige apontar para o
  repositório Git da harness.