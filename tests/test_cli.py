"""Tests for CLI interface."""

from crawlspace.cli import app


def test_cli_app_exists() -> None:
    """Test that CLI app is properly initialized."""
    assert app is not None
    assert "crawlspace" in app.name


def test_cli_help() -> None:
    """Test help command."""
    # Basic test - we'll add more comprehensive tests later
    assert app.help == "Track rental prices across listing platforms"
