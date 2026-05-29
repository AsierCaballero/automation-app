"""CLI package for Automation App."""

import typer
from rich.console import Console

from cli.auth import auth_app
from cli.tasks import task_app
from cli.web import web_app

app = typer.Typer(
    name="automation",
    help="Automation App CLI - DevOps automation with CLI + Web Dashboard",
    add_completion=False,
)
console = Console()

app.add_typer(auth_app, name="auth", help="Authentication commands")
app.add_typer(task_app, name="task", help="Task management commands")
app.add_typer(web_app, name="web", help="Web dashboard commands")


def main():
    """Main entry point."""
    app()


if __name__ == "__main__":
    main()
