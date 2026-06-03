"""Authentication CLI commands."""

from typing import Optional
import typer
from rich.console import Console
from typing_extensions import Annotated

from app.core.database import get_db_context
from app.services import (
    create_access_token, authenticate_user,
    create_default_admin,
)

console = Console()
auth_app = typer.Typer(
    name="auth",
    help="Authentication commands",
    add_completion=False,
)


@auth_app.command()
def login(
    username: str = typer.Option(..., "--username", "-u", prompt=True),
    password: str = typer.Option(..., "--password", "-p", prompt=True, hide_input=True),
    save_token: bool = typer.Option(True, "--save-token/--no-save-token"),
) -> None:
    """Authenticate and save token."""
    with get_db_context() as db:
        user = authenticate_user(db, username, password)
        if not user:
            console.print("[red]Invalid credentials[/red]")
            raise typer.Exit(1)

        token = create_access_token(data={"sub": user.username})
        console.print(f"[green]Logged in as {user.username}[/green]")

        if save_token:
            import os
            token_file = os.path.expanduser("~/.automation_token")
            os.makedirs(os.path.dirname(token_file), exist_ok=True)
            with open(token_file, "w") as f:
                f.write(token)
            console.print("[dim]Token saved to ~/.automation_token[/dim]")


@auth_app.command()
def logout() -> None:
    """Logout and remove saved token."""
    import os
    token_file = os.path.expanduser("~/.automation_token")
    if os.path.exists(token_file):
        os.remove(token_file)
        console.print("[green]Logged out successfully[/green]")
    else:
        console.print("[yellow]No token found[/yellow]")


@auth_app.command()
def add_user(
    username: str = typer.Option(..., "--username", "-u"),
    email: str = typer.Option(..., "--email", "-e"),
    password: str = typer.Option(..., "--password", "-p"),
    full_name: Optional[str] = typer.Option(None, "--name", "-n"),
    admin: bool = typer.Option(False, "--admin"),
) -> None:
    """Add a new user (admin only)."""
    from app.models import User
    from app.services import get_password_hash

    with get_db_context() as db:
        existing = db.query(User).filter(
            (User.username == username) | (User.email == email)
        ).first()
        if existing:
            console.print("[red]Username or email already exists[/red]")
            raise typer.Exit(1)

        user = User(
            username=username,
            email=email,
            full_name=full_name,
            hashed_password=get_password_hash(password),
            is_superuser=admin,
        )
        db.add(user)
        db.commit()
        console.print(f"[green]User '{username}' created[/green]")
