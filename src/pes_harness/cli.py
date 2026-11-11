"""Interface de linha de comandos da pes-harness."""

from pathlib import Path

import typer
from copier import run_copy

from pes_harness import __version__

TEMPLATE_DIR = Path(__file__).parent / "templates" / "python"

app = typer.Typer(
    help= "Harness reutilizável para projetos Python desenvolvidos com agentes de IA",
    no_args_is_help=True,
)

def _mostrar_versao(valor: bool) -> None:
    if valor:
        typer.echo(f"pes-harness {__version__}")
        raise typer.Exit()

@app.callback()
def principal(
    versao: bool = typer.Option(
        False,
        "--version",
        callback=_mostrar_versao,
        is_eager=True,
        help= "Mostrar a versão e sair.",
    ),
) -> None:
    """Criar e evoluir projetos Python"""

@app.command()
def new(
    nome: str = typer.Argument(..., help="Nome do novo projeto (ex.: meu-projeto)."),
    destino: Path = typer.Option(
        Path("."), "--destino", "-d", help="Pasta onde o projeto é criado."
    ),
    defaults: bool = typer.Option(
        False, "--defaults", help="Usar os valores por omissão, sem perguntas"
    ),
) -> None:
    """Criar um novo projeto a partir do template"""
    pasta_projeto = destino / nome
    if pasta_projeto.exists():
        typer.echo(f"Erro: a pasta '{pasta_projeto}' já existe.", err=True)
        raise typer.Exit(code=1)

    run_copy(
        str(TEMPLATE_DIR),
        pasta_projeto,
        data= {"project_name": nome},
        defaults=defaults,
        quiet=True,
    )
    typer.echo(f"Projeto criado em {pasta_projeto}")
    typer.echo("Próximos passos:")
    typer.echo(f"    cd {pasta_projeto}")
    typer.echo("    git init")
    typer.echo("    uv sync")
    typer.echo("    uv run pytest")