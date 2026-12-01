# ADR-0006: Projetos gerados incluem ruff e integração contínua

- Estado: aceite
- Data: 2026-12-01

## Contexto

O ADR-0004 definiu o ruff e o GitHub Actions para o repositório da própria
harness. Mas o objetivo da harness é que **cada projeto gerado** já traga
estas verificações, para que o agente de IA e a equipa trabalhem desde o
primeiro commit com análise estática e CI.

Ao testar um projeto gerado, encontrámos um problema: o código Python do
template (`__init__.py.jinja`, `test_smoke.py.jinja`) não passava no ruff
(ordem dos imports, linhas vazias, quebra de linha final). O CI da harness
não detetava isto, porque o ruff só analisa ficheiros `.py` e ignora os
`.jinja`.

## Alternativas consideradas

### Como incluir o workflow de CI no template

1. **Não incluir** — o utilizador configura o CI sozinho / contras: o
   projeto gerado não cumpriria o requisito de CI e cada pessoa faria
   à sua maneira.
2. **`ci.yml.jinja` (processado pelo Jinja)** — prós: permitiria
   personalizar o workflow / contras: o GitHub Actions usa a sintaxe
   `${{ ... }}`, que o Jinja tentaria substituir, estragando o ficheiro.
3. **`ci.yml` estático (sem `.jinja`)** — prós: o Copier copia-o tal como
   está, igual ao do repositório da harness / contras: não é
   personalizável por projeto (não é necessário por agora).

### Como lidar com o `uv.lock` num projeto acabado de gerar

O CI usa `uv sync --locked`, que falha se não existir `uv.lock`, e um
projeto acabado de gerar ainda não o tem.

1. **CI sem `--locked`** — prós: funciona sempre / contras: perde a
   garantia de reprodutibilidade (o CI poderia usar versões diferentes).
2. **Gerar o `uv.lock` automaticamente com uma tarefa do Copier** — prós:
   o projeto fica pronto / contras: obriga o Copier a executar comandos
   no computador do utilizador (`--trust`), o que é um risco de segurança
   e torna a geração mais lenta e dependente da rede.
3. **Manter `--locked` e explicar no README** que o primeiro passo é
   `uv sync` e o commit do `uv.lock` — prós: mantém a reprodutibilidade
   sem executar comandos durante a geração / contras: depende de o
   utilizador seguir a instrução (se não seguir, o CI falha e avisa).

### Como evitar que o template volte a gerar código inválido

1. **Rever à mão** — contras: fácil de esquecer.
2. **Teste automático que gera um projeto e corre o ruff dentro dele** —
   prós: qualquer alteração ao template que quebre as regras faz falhar
   o CI da harness.

## Decisão

- O template inclui `.github/workflows/ci.yml` **estático**, com os mesmos
  passos do CI da harness: `uv sync --locked`, `ruff check`,
  `ruff format --check` e `pytest`.
- O `pyproject.toml.jinja` inclui o `ruff` nas dependências de
  desenvolvimento e configura as regras `E`, `F`, `I` e `B`.
- O `README.md.jinja` explica que o primeiro passo é `uv sync` e o commit
  do `uv.lock`.
- O teste `test_projeto_gerado_passa_no_ruff` gera um projeto numa pasta
  temporária e corre `ruff check` e `ruff format --check` dentro dele.
  Este teste foi escrito antes da correção, falhou, e passou depois de
  corrigidos os ficheiros do template.

## Consequências

**Mais fácil:**

- cada projeto gerado tem análise estática e CI desde o primeiro commit;
- o agente de IA recebe feedback automático no PR se gerar código que
  não cumpra as regras;
- alterações ao template que gerem código inválido são detetadas pelo
  CI da harness.

**Mais difícil / riscos aceites:**

- o utilizador tem de fazer `uv sync` e o commit do `uv.lock` antes do
  primeiro push; caso contrário, o primeiro CI falha;
- o `ci.yml` está duplicado (repositório da harness e template); uma
  alteração a um tem de ser feita também no outro;
- o teste do template corre o ruff da harness com a configuração do
  projeto gerado; se as versões do ruff divergirem muito, os resultados
  podem diferir ligeiramente dos do CI do projeto gerado.