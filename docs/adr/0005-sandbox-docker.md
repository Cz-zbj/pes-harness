# ADR-0005: Ambiente isolado com Docker e Dev Containers

- Estado: aceite
- Data: 2026-12-01

## Contexto

O enunciado pede um ambiente de execução reprodutível e isolado. A equipa usa
sistemas diferentes (Linux e macOS), pelo que o ambiente não pode depender da
máquina de cada programador.

Além disso, os projetos criados pela harness destinam-se a ser desenvolvidos
com apoio de um agente de IA (ex.: Claude Code), que executa comandos no
terminal. Queremos limitar o que esses comandos podem afetar na máquina do
programador.

## Alternativas consideradas

1. **Apenas ambientes virtuais (uv / venv)** — reprodutível ao nível das
   dependências Python, mas não isola o sistema: o agente continua a correr
   diretamente na máquina local.
2. **Máquina virtual (ex.: Vagrant + VirtualBox)** — isolamento forte, mas
   pesada (GB de disco, arranque lento) e pouco prática em portáteis.
3. **Nix** — reprodutibilidade máxima, mas curva de aprendizagem elevada e
   sem isolamento de processos por si só.
4. **Docker + Dev Container** — contentor leve, arranque rápido, padrão da
   indústria; o Dev Container é suportado pelo VS Code, GitHub Codespaces e
   ferramentas de agentes.

## Decisão

Opção 4. O template gera, em cada projeto:

- `Dockerfile` baseado em `python:<versão>-slim`, com o uv numa versão fixa e
  as dependências instaladas a partir do `uv.lock` (`--locked`);
- `.dockerignore`, para não copiar `.venv`, caches ou `.env` para a imagem;
- `.devcontainer/devcontainer.json`, para desenvolver (e correr o agente)
  dentro do contentor.

O ambiente virtual fica em `/opt/venv` dentro do contentor, para não colidir
com o `.venv` da máquina local quando a pasta do projeto é montada.

O Dockerfile copia primeiro `pyproject.toml` e `uv.lock` e só depois o
código, para aproveitar a cache de camadas do Docker.

O CI da harness gera um projeto de exemplo, constrói a imagem e corre os
testes dentro do contentor (teste ponta a ponta).

## Consequências

- (+) Mesmo ambiente em Linux, macOS e no CI.
- (+) O agente de IA pode trabalhar dentro de um sandbox.
- (+) O Dockerfile do template é verificado automaticamente no CI.
- (−) Requer Docker instalado para usar o contentor localmente.
- (−) O contentor corre como `root`; em Linux, ficheiros criados dentro da
  pasta montada podem ficar com dono `root`.
- (−) O projeto gerado precisa de um `uv.lock` (criado com `uv sync`) antes
  do primeiro `docker build`.
- (−) Isolamento menor do que numa máquina virtual (o kernel é partilhado).