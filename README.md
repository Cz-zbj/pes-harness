# pes-harness
 
Reusable harness for creating and evolving Python projects developed with
the help of AI coding agents (Claude Code, Codex, Cursor, OpenCode, ...).
 
With a single command, it generates a project that already includes an
isolated environment, dependency management, tests, static analysis,
continuous integration and instructions for agents.
 
> Project for the Software Engineering Practice course (Prática de Engenharia de Software, FCUL, 2026/27).
 
## Authors
 
| Name | Student number |
| --- | --- |
| Cristiano Zhou | fc65581 |
| Sofia Ye | fc65637 |
 
## Requirements
 
- [uv](https://docs.astral.sh/uv/) — installs and manages Python automatically
- Git
- Docker (optional, for the isolated environment)
- Windows: use WSL2 (Ubuntu)
 
## Installation
 
```bash
git clone https://github.com/Cz-zbj/pes-harness.git
cd pes-harness
uv sync
```
 
## Usage
 
```bash
uv run pes-harness --help
uv run pes-harness --version
uv run pes-harness new my-project --destino ~/projects
```
 
Copier asks for the description, the author and the Python version.
To use the default values without any prompts (useful in CI and for agents):
 
```bash
uv run pes-harness new my-project --destino ~/projects --defaults
```
 
After the project is generated:
 
```bash
cd ~/projects/my-project
git init
uv sync
uv run pytest
```
 
## What the generated project includes
 
| File / folder | Purpose |
| --- | --- |
| `pyproject.toml`, `.python-version` | dependencies, Python version, ruff rules |
| `src/<package>/`, `tests/` | source code and tests (pytest) |
| `.gitignore` | files excluded from Git |
| `Dockerfile`, `.dockerignore` | reproducible container |
| `.devcontainer/devcontainer.json` | develop inside the container (VS Code / Codespaces) |
| `.github/workflows/ci.yml` | CI: ruff check, ruff format, pytest |
| `AGENTS.md`, `CLAUDE.md` | instructions for AI agents |
| `.claude/settings.json` | hooks (ruff after every edit) and forbidden commands |
| `.copier-answers.yml` | recorded answers, used by `copier update` |
 
## Developing the harness
 
```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
```
 
We follow GitHub Flow: each feature was developed on its own branch and
merged through a Pull Request with review and CI. Branches were deleted
after merging; their history is preserved in the merge commits on `main`.
Contribution guidelines are in [CONTRIBUTING.md](CONTRIBUTING.md).
 
## Documentation
 
- [Architecture](docs/arquitetura.md)
- [Limitations](docs/limitacoes.md)
- [Technical decisions (ADR)](docs/adr/)
- [Instructions for agents](AGENTS.md)
 
