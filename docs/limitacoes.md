# Limitações conhecidas

As razões de cada escolha estão nos ADRs (`docs/adr/`).

## Âmbito

- **Só Python.** Há um único template, para projetos Python pequenos.
  Preferimos um caso bem feito a vários incompletos (ADR-0001).
- **Só GitHub Actions.** Projetos noutras plataformas (ex.: GitLab) não têm CI.
- **Sem CD.** A harness não publica nem faz deploy dos projetos gerados.
- **Windows só com WSL2.** Não foi testado em Windows nativo.

## Processo

- **`main` sem proteção técnica.** No plano gratuito, repositórios privados
  não têm proteção de branches; "só merge com CI verde e revisão" é uma regra
  da equipa (ADR-0002).
- **CI só em Linux.** Problemas exclusivos de macOS ou Windows podem passar.
- **É preciso `uv.lock` primeiro.** Num projeto novo, o CI e o `docker build`
  falham até se correr `uv sync` e fazer commit do lock.

## Agentes de IA

- **O `AGENTS.md` é só texto.** O agente pode ignorá-lo; por isso o CI e a
  revisão dos PRs continuam a ser a garantia final.
- **Hooks só no Claude Code.** Outros agentes não aplicam o
  `.claude/settings.json`, e a lista de comandos proibidos pode ser
  contornada (ex.: `git push -f` em vez de `--force`).

## Ambiente

- **Contentor não é máquina virtual.** Partilha o kernel e corre como `root`;
  um agente pode alterar os ficheiros do projeto montado, mas não o resto da
  máquina.