# ADR-0004: Análise estática com ruff e integração contínua com GitHub Actions

- Estado: aceite
- Data: 2026-11-11

## Contexto

O projeto é desenvolvido por duas pessoas em sistemas operativos diferentes
(Windows com WSL2 e macOS) e com apoio de um agente de IA, que gera código
rapidamente mas pode introduzir erros ou estilo inconsistente.

Precisamos de:

- detetar erros e más práticas sem executar o código (análise estática);
- manter um estilo de código uniforme entre os dois membros e o agente;
- verificar automaticamente cada alteração antes de entrar no `main`.

## Alternativas consideradas

### Análise estática

1. **flake8 + black + isort** — prós: ferramentas maduras e muito usadas /
   contras: três ferramentas, três configurações e três versões para manter.
2. **pylint** — prós: muitas regras, análise profunda / contras: lento e com
   muitos falsos positivos, o que leva a ignorar avisos.
3. **ruff** — prós: uma única ferramenta para lint e formatação, muito rápida
   (escrita em Rust), compatível com o estilo do black, do mesmo autor do uv
   (Astral) / contras: mais recente, algumas regras de pylint ainda não existem.

### Integração contínua

1. **GitLab CI** — prós: muito completo / contras: obrigaria a mudar o
   repositório para outra plataforma.
2. **Jenkins** — prós: totalmente configurável / contras: exige instalar e
   manter um servidor próprio, demasiado pesado para duas pessoas.
3. **Apenas hooks locais (pre-commit)** — prós: feedback imediato /
   contras: podem ser ignorados (`git commit --no-verify`) e dependem do
   ambiente de cada pessoa.
4. **GitHub Actions** — prós: integrado no GitHub, gratuito para este uso,
   resultado visível diretamente no Pull Request, configurado num ficheiro
   versionado no repositório / contras: dependência da plataforma GitHub.

## Decisão

Usamos o **ruff** como linter (`ruff check`) e formatador (`ruff format`).
Está instalado como dependência de desenvolvimento (`uv add --dev ruff`), com a
versão exata fixada no `uv.lock`, para que todos usem a mesma versão.
Por agora usamos as regras por omissão; serão alargadas no passo de análise
estática (ruff com mais regras e mypy).

Usamos o **GitHub Actions** com o workflow `.github/workflows/ci.yml`, que corre
em cada push para o `main` e em cada Pull Request, numa máquina Ubuntu limpa:

1. `uv sync --locked` — instala exatamente as dependências do `uv.lock` e
   falha se o lock estiver desatualizado;
2. `uv run ruff check .` — análise estática;
3. `uv run ruff format --check .` — verifica a formatação sem alterar ficheiros;
4. `uv run pytest` — testes automáticos.

## Consequências

**Mais fácil:**

- erros e problemas de estilo são detetados automaticamente em cada PR,
  incluindo código gerado pelo agente de IA;
- o histórico tem menos alterações de "ruído" (só formatação);
- o CI prova que o projeto funciona fora das nossas máquinas, num ambiente limpo.

**Mais difícil / riscos aceites:**

- antes de cada commit é preciso correr `uv run ruff format .`, ou o CI falha;
- o CI só corre em Linux; problemas exclusivos de macOS ou Windows podem não
  ser detetados (pode ser resolvido mais tarde com uma matriz de sistemas);
- sem proteção técnica do `main`, um CI vermelho não bloqueia o merge
  automaticamente: a regra "só fazer merge com CI verde" é uma convenção
  da equipa (ver CONTRIBUTING.md);
- as actions estão fixadas por versão principal (`@v4`, `@v6`) e não por hash,
  o que é mais simples mas confia nos autores dessas actions.