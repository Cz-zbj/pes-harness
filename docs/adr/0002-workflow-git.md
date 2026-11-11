# ADR-0002: Fluxo de trabalho Git

- Estado: aceite
- Data: 2026-11-11

## Contexto

O processo de desenvolvimento tem de ser rastreável. Somos dois
programadores e um agente de IA a produzir alterações.

## Alternativas consideradas

1. **Git Flow** (main, develop, release/*, hotfix/*) — pensado para
   lançamentos planeados e equipas grandes; demasiada cerimónia para nós.
2. **Trunk-based** (commits diretos em main) — rápido, mas sem revisão e
   arriscado com código gerado por IA.
3. **GitHub Flow** (main estável + branches curtos + Pull Requests).

## Decisão

GitHub Flow, com Conventional Commits e tags SemVer anotadas.
Todas as alterações, incluindo as geradas pelo agente, entram em `main`
através de Pull Request revisto pelo outro membro.

A proteção técnica de branches não está disponível em repositórios privados
no plano gratuito do GitHub. Por isso, a regra "nunca fazer push direto para
`main`" é cumprida por acordo da equipa.

## Consequências

- (+) Histórico legível; cada alteração ligada a um PR.
- (+) Revisão obrigatória funciona como controlo sobre o código da IA.
- (+) Conventional Commits permitem gerar changelog automaticamente.
- (−) Um pouco mais lento do que commits diretos.
- (−) Sem garantia técnica: um push direto por engano é possível.
- Revisão futura: ativar proteção de `main` (ruleset) quando o repositório
  se tornar público ou passar a um plano que o permita.