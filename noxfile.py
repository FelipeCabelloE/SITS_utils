"""Nox sessions for SITS_utils testing, linting, and type checking."""

import nox

PYTHON_VERSIONS = ["3.10", "3.11", "3.12", "3.13", "3.14"]


def install_deps(session: nox.Session) -> None:
    """Install dependencies for the session using uv."""
    session.run_install(
        "uv",
        "sync",
        "--quiet",
        "--group",
        "dev",
        f"--python={session.virtualenv.location}",
        env={"UV_PROJECT_ENVIRONMENT": session.virtualenv.location},
        external=True,
    )


@nox.session
def lint(session: nox.Session) -> None:
    """Run ruff linter."""
    session.install("ruff")
    session.run("ruff", "check", "sits/", "tests/")


@nox.session
def format(session: nox.Session) -> None:
    """Run ruff formatter (check only, no auto-fix)."""
    session.install("ruff")
    session.run("ruff", "format", "--check", "sits/", "tests/")


@nox.session
def typecheck(session: nox.Session) -> None:
    """Run pyright type checker."""
    session.install("pyright")
    install_deps(session)
    session.run("pyright", "sits/", "tests/")


@nox.session(venv_backend="uv", python="3.10")
def test(session: nox.Session) -> None:
    """Run pytest with coverage on default Python version."""
    install_deps(session)
    session.run(
        "pytest",
        "--cov=sits",
        "--cov-report=term-missing",
        "--cov-report=html",
        "tests/",
    )


@nox.session(venv_backend="uv", python=PYTHON_VERSIONS)
def test_all(session: nox.Session) -> None:
    """Run pytest with coverage across all Python versions.

    Run in parallel with: nox -s test-all -p 4
    """
    install_deps(session)
    session.run(
        "pytest",
        "--cov=sits",
        "--cov-report=term-missing",
        "tests/",
    )


@nox.session
def clean(session: nox.Session) -> None:
    """Clean up generated files."""
    session.run("rm", "-rf", ".nox", external=True)
    session.run("rm", "-rf", "htmlcov", external=True)
    session.run("rm", "-rf", ".coverage", external=True)
    session.run("rm", "-rf", "tests/.pytest_cache", external=True)
    session.run("rm", "-rf", "sits/.pytest_cache", external=True)
