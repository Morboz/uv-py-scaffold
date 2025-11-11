# Project Context

## Purpose

**Python Project Scaffold** is a command-line tool for quickly creating modern Python projects with best practices built-in. It automates the tedious process of setting up a new Python project from scratch, reducing setup time from ~30 minutes to ~2 minutes.

The tool generates pre-configured Python projects with:
- Fast dependency management via `uv`
- Clean `src/` layout for module organization
- Automated linting and formatting with `ruff`
- Pre-commit hooks for code quality enforcement
- Optional testing with `pytest`
- Optional Git repository initialization
- Support for both library and CLI application project types

## Tech Stack

- **Python 3.9+** - Core language (default target: 3.9, customizable)
- **uv** - Modern, fast Python package manager and resolver
- **ruff** - All-in-one linter, formatter, and checker (replaces flake8, black, isort)
- **pre-commit** - Git hook framework for automated code quality checks
- **pytest** (optional) - Testing framework with coverage support
- **click** (optional, for CLI apps) - Framework for building beautiful CLI applications
- **hatchling** - Modern Python build backend
- **Git** (optional) - Version control with pre-commit integration

## Project Conventions

### Code Style

- **Line length**: 88 characters (ruff default)
- **Linting rules**: E (pycodestyle errors), W (pycodestyle warnings), F (pyflakes), I (isort)
- **Import sorting**: Compatible with isort, marks project modules as first-party
- **Formatter**: ruff-format (black-compatible)
- **Quotes**: Double quotes
- **Indentation**: 4 spaces
- **Type hints**: Recommended for better code clarity
- **Docstrings**: Standard Python style

**Ruff Configuration** (`pyproject.toml`):
```toml
[tool.ruff]
line-length = 88
target-version = "py39"

[tool.ruff.lint]
select = ["E", "W", "F", "I"]
ignore = []

[tool.ruff.lint.isort]
known-first-party = ["{module_name}"]
```

### Architecture Patterns

- **src/ layout**: Clean module organization with `src/{module_name}/` structure
- **Single-purpose modules**: Each module has a clear, focused responsibility
- **Entry points**: For CLI apps, uses `__main__.py` with click decorators
- **Build system**: hatchling for standardized packaging
- **Configuration**: Centralized in `pyproject.toml` following PEP 621
- **Minimal dependencies**: Only essential tools included by default

### Testing Strategy

- **Framework**: pytest (optional, included via `--pytest` flag)
- **Coverage**: pytest-cov for code coverage reporting
- **Test location**: `tests/` directory parallel to `src/`
- **Test files**: Named `test_*.py` or `*_test.py`
- **Test classes**: Prefixed with `Test*`
- **Test functions**: Prefixed with `test_*`
- **Configuration**: Strict markers enabled, verbose output

**Pytest Configuration** (`pyproject.toml`):
```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py", "*_test.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = "-ra -q --strict-markers"
```

### Git Workflow

- **Branching model**: Standard feature branch workflow
- **Pre-commit hooks**: Automatically installed when using `--git` flag
- **Hook configuration** (`.pre-commit-config.yaml`):
  - `ruff` - Linting with autofix
  - `ruff-format` - Code formatting
  - `trailing-whitespace` - Remove trailing whitespace
  - `end-of-file-fixer` - Ensure files end with newline
  - `check-yaml` - Validate YAML syntax
  - `check-added-large-files` - Prevent large files
  - `check-merge-conflict` - Detect merge conflict markers

**Pre-commit Versions**:
- ruff-pre-commit: v0.8.6
- pre-commit-hooks: v5.0.0

**Development Workflow**:
1. Create project with `python scaffold.py myproject --git`
2. Install dependencies: `uv sync`
3. Activate virtual environment: `source .venv/bin/activate`
4. Run tests: `uv run pytest`
5. Run linters: `uv run ruff check .`
6. Format code: `uv run ruff format .`
7. Pre-commit runs automatically on `git commit`

## Domain Context

**Problem Space**: Developer tools and project scaffolding

This tool addresses the common pain point of manual Python project setup. Traditional setup involves:
1. Creating project directory
2. Setting up virtual environment
3. Installing dependencies manually
4. Configuring pyproject.toml
5. Setting up linters (flake8, black, isort)
6. Configuring pre-commit hooks
7. Creating test structure
8. Writing .gitignore
9. Initializing git

**Target Users**:
- Python developers starting new projects
- Teams establishing consistent project standards
- Developers who want modern tooling without manual configuration
- Educators teaching Python best practices

**Generated Projects Support**:
- **Library projects**: Standard Python packages with clean structure
- **CLI applications**: Executable tools with click-based interfaces and console scripts

## Important Constraints

- **Minimum Python version**: 3.9 (configurable, but 3.9 is default)
- **Required tool**: uv must be installed (auto-installed if missing via pip)
- **Build system**: hatchling ( PEP 517/518 compliant)
- **Name validation**: Project names must start with letter or underscore, contain only letters, numbers, underscores, or hyphens
- **Output location**: Cannot overwrite existing directories
- **Git requirement**: Git must be installed to use `--git` flag
- **No magic trailing commas**: Disabled in ruff-format for consistent diffs
- **Line ending**: Auto-detected by ruff-format

## External Dependencies

- **uv**: Rust-based Python package manager (https://astral.sh/uv/)
  - Used for: Dependency management, virtual environment creation, package installation
  - Automatically handles pre-commit installation

- **ruff**: Fast Python linter written in Rust (https://docs.astral.sh/ruff/)
  - Used for: Linting, formatting, import sorting
  - Replaces: flake8, black, isort, pyupgrade

- **pre-commit**: Git hook framework (https://pre-commit.com/)
  - Used for: Automated code quality checks before commits
  - Hooks: Ruff formatting/linting, whitespace cleanup, file checks

- **hatch**: Modern Python project manager (https://hatch.pypa.io/)
  - Used for: Build backend (hatchling) for packaging

- **click** (optional): Composable command line interface toolkit (https://click.palletsprojects.com/)
  - Used for: Building CLI applications when `--app-type app` is specified
  - Version: >=8.0.0

- **pytest** (optional): Testing framework (https://docs.pytest.org/)
  - Used for: Unit testing, integration testing
  - Version: >=7.0.0
  - With: pytest-cov>=4.0.0 for coverage reporting
