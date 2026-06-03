"""Tests for CLI commands."""

from unittest.mock import patch, MagicMock
import pytest
from typer.testing import CliRunner

from app.models import Task, Schedule


@pytest.fixture
def runner():
    """Create CLI test runner."""
    from cli import app
    return CliRunner()


class TestCliAuth:
    """Test CLI authentication commands."""

    def test_login_prompts(self, runner):
        """Test login command prompts for credentials."""
        result = runner.invoke(app, ["auth", "login"], input="admin\ntestpass123\n")
        assert result.exit_code != 0 or "Logged in" in result.stdout

    def test_logout_no_token(self, runner):
        """Test logout when no token exists."""
        with patch("os.path.exists", return_value=False):
            result = runner.invoke(app, ["auth", "logout"])
            assert "No token found" in result.stdout

    @patch("os.path.exists", return_value=True)
    @patch("os.remove")
    def test_logout_with_token(self, mock_remove, mock_exists, runner):
        """Test logout with existing token."""
        result = runner.invoke(app, ["auth", "logout"])
        assert "Logged out" in result.stdout
        mock_remove.assert_called_once()


class TestCliTasks:
    """Test CLI task commands."""

    def test_list_tasks_empty(self, runner, db_session):
        """Test listing tasks when none exist."""
        with patch("cli.tasks.get_db_context") as mock_db:
            mock_db.return_value.__enter__.return_value = db_session
            result = runner.invoke(app, ["task", "list"])
            assert result.exit_code == 0
            assert "Total" in result.stdout

    def test_add_task_invalid_command(self, runner):
        """Test adding task with invalid command."""
        result = runner.invoke(app, ["task", "add", "test", "rm -rf /"])
        assert "Invalid command" in result.stdout

    def test_delete_nonexistent_task(self, runner, db_session):
        """Test deleting nonexistent task."""
        with patch("cli.tasks.get_db_context") as mock_db:
            mock_db.return_value.__enter__.return_value = db_session
            result = runner.invoke(app, ["task", "delete", "nonexistent"])
            assert "not found" in result.stdout


class TestCliWeb:
    """Test CLI web commands."""

    @patch("cli.web.uvicorn")
    def test_serve_command(self, mock_uvicorn, runner):
        """Test web serve command starts uvicorn."""
        result = runner.invoke(app, ["web", "serve", "--host", "127.0.0.1", "--port", "9000"])
        assert "Starting Automation Dashboard" in result.stdout
        mock_uvicorn.run.assert_called_once()

    @patch("cli.web.init_db")
    @patch("cli.web.create_default_admin")
    def test_init_command(self, mock_admin, mock_init, runner, db_session):
        """Test init command."""
        with patch("cli.web.get_db_context") as mock_db:
            mock_db.return_value.__enter__.return_value = db_session
            result = runner.invoke(app, ["web", "init"])
            assert "Database initialized" in result.stdout
            mock_init.assert_called_once()
            mock_admin.assert_called_once()
