"""Web dashboard CLI commands."""

import typer
from rich.console import Console

from app.core import init_db
from app.core.database import get_db_context
from app.services import create_default_admin

console = Console()
web_app = typer.Typer(
    name="web",
    help="Web dashboard commands",
    add_completion=False,
)


@web_app.command()
def serve(
    host: str = typer.Option("0.0.0.0", "--host"),
    port: int = typer.Option(8000, "--port"),
    reload: bool = typer.Option(False, "--reload"),
) -> None:
    """Start the web dashboard."""
    import uvicorn

    console.print(f"[blue]Starting Automation Dashboard on http://{host}:{port}[/blue]")
    console.print("[dim]Press Ctrl+C to stop[/dim]")

    uvicorn.run(
        "app.api.main:app",
        host=host,
        port=port,
        reload=reload,
        log_level="info",
    )


@web_app.command()
def init() -> None:
    """Initialize the database and create default admin."""
    init_db()
    with get_db_context() as db:
        create_default_admin(db)
    console.print("[green]Database initialized[/green]")
    console.print("[dim]Default admin credentials: admin / admin123[/dim]")
