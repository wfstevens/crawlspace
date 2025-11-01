"""Nox automation for testing and quality checks."""

import nox


@nox.session(python=["3.10", "3.11", "3.12"])
def test(session: nox.Session) -> None:
    """Run unit tests with coverage."""
    session.run("uv", "sync", "--dev", external=True)
    session.run("uv", "run", "pytest", "--cov", "--cov-report=html", external=True)


@nox.session
def lint(session: nox.Session) -> None:
    """Run linting checks."""
    session.run("uv", "run", "ruff", "check", "src/", "tests/", external=True)


@nox.session
def format_check(session: nox.Session) -> None:
    """Check code formatting."""
    session.run(
        "uv", "run", "ruff", "format", "--check", "src/", "tests/", external=True
    )


@nox.session
def format_fix(session: nox.Session) -> None:
    """Auto-format code."""
    session.run("uv", "run", "ruff", "format", "src/", "tests/", external=True)


@nox.session
def type_check(session: nox.Session) -> None:
    """Run type checking."""
    session.run("uv", "run", "mypy", "src/", external=True)
