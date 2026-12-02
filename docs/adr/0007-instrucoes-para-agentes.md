# ADR-0007: Instruções e automatismos para agentes de IA

- Estado: aceite
- Data: 2026-12-01

## Contexto

O enunciado pede que a harness apoie um agente de desenvolvimento (Cursor,
Claude, Codex, OpenCode). Um agente começa cada sessão sem conhecer as
convenções do projeto: pode usar `pip` em vez de `uv`, não correr os testes,
ou fazer push diretamente para `main`.

## Alternativas consideradas

1. **Sem instruções** — o agente depende só do que consegue inferir do código.
2. **Ficheiro específico de cada ferramenta** (`CLAUDE.md`, `.cursorrules`, ...)
   — funciona, mas duplica as mesmas regras em vários ficheiros.
3. **`AGENTS.md`** — convenção aberta suportada por vários agentes; um único
   ficheiro com as regras.
4. **Automatismos (hooks)** — em vez de só pedir, executar verificações
   automaticamente depois de cada alteração. Específico de cada ferramenta.

## Decisão

Combinar 3 e 4:

- `AGENTS.md` no template, com descrição do projeto, comandos exatos e regras
  (testes obrigatórios, `uv` em vez de `pip`, branches e PR, Conventional
  Commits, sem segredos no código);
- `CLAUDE.md` que apenas importa o `AGENTS.md` (`@AGENTS.md`), para não duplicar;
- `.claude/settings.json` com um hook `PostToolUse` que corre `ruff format` e
  `ruff check --fix` depois de cada edição, e regras `deny` para comandos
  perigosos (`rm -rf`, `git push --force`, leitura do `.env`);
- o próprio repositório da harness tem também `AGENTS.md` e `CLAUDE.md`.

## Consequências

- (+) Qualquer agente compatível com `AGENTS.md` recebe as mesmas regras.
- (+) Com Claude Code, a formatação e a análise estática são aplicadas
  automaticamente, mesmo que o agente se esqueça.
- (+) Junto com os testes, o CI, os PRs e o Dev Container, forma um ciclo de
  feedback: o agente altera, as ferramentas verificam, o agente corrige.
- (−) As instruções são texto: um agente pode não as seguir. Por isso as
  verificações importantes também estão no CI.
- (−) Os hooks e permissões são específicos do Claude Code; outros agentes
  só recebem o `AGENTS.md`.