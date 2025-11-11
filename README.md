# Python Project Scaffold

A command-line tool for quickly creating modern Python projects with best practices built-in.

## Features

- **uv** - Fast, modern Python package manager
- **src/** layout - Clean module organization
- **ruff** - All-in-one linter, formatter, and checker
- **pre-commit hooks** - Automated code quality checks
- **pytest** support (optional) - Testing framework
- **Git integration** (optional) - Version control initialization
- **Python version control** - Specify Python version (default: 3.9)
- **App types** - Create either libraries or executable CLI applications

## Installation

### Install uv (if you haven't already)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Option 1: Install directly from GitHub (recommended)

```bash
uv pip install https://github.com/Morboz/uv-py-scaffold.git
```

### Option 2: Use from source (for development)

```bash
git clone <repository-url>
cd uv-py-scaffold
uv sync
```


## Quick Start

### Use the scaffold

```bash
# Basic usage
uv run scaffold myproject

# With specific Python version
uv run scaffold myproject --python-version 3.11

# With pytest and git
uv run scaffold myproject --pytest --git

# Create a CLI application
uv run scaffold myproject --app-type app

# Create a CLI app with all features
uv run scaffold myproject --app-type app --pytest --git

# Custom output directory
uv run scaffold myproject -o /path/to/projects
```

## Command-Line Options

```
usage: scaffold [-h] [-o OUTPUT] [--pytest] [--git]
                [--python-version PYTHON_VERSION] [--app-type {lib,app}]
                [--yes]
                name

Create a new Python project with uv, ruff, and pre-commit

positional arguments:
  name                  Name of the project to create

options:
  -h, --help            show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Output directory (default: current directory)
  --pytest              Include pytest for testing
  --git                 Initialize git repository and install pre-commit hooks
  --python-version PYTHON_VERSION
                        Python version requirement (default: 3.9)
  --app-type {lib,app}  Type of project to create: 'lib' for library, 'app'
                        for executable (default: lib)
  --yes, -y             Skip confirmation prompt
```

## Generated Project Structure

```
myproject/
├── pyproject.toml
├── README.md
├── .gitignore
├── .pre-commit-config.yaml
├── src/
│   └── myproject/
│       └── __init__.py
└── tests/
    └── test_main.py (if --pytest is used)
```

## Tool Configuration

### Ruff (Linting & Formatting)

The scaffold configures ruff with:

- **Line length**: 88 characters
- **Linting rules**: E (pycodestyle errors), W (pycodestyle warnings), F (pyflakes), I (isort)
- **Import sorting**: Compatible with isort, marks project modules as first-party
- **Automatic formatting**: Compatible with black

Configuration in `pyproject.toml`:

```toml
[tool.ruff]
line-length = 88
target-version = "py39"

[tool.ruff.lint]
select = ["E", "W", "F", "I"]
ignore = []

[tool.ruff.lint.isort]
known-first-party = ["myproject"]
```

### Pre-commit Hooks

The scaffold sets up pre-commit with:

1. **ruff** - Linting and autofix
2. **ruff-format** - Code formatting
3. **trailing-whitespace** - Remove trailing whitespace
4. **end-of-file-fixer** - Ensure files end with newline
5. **check-yaml** - Validate YAML syntax
6. **check-added-large-files** - Prevent large files
7. **check-merge-conflict** - Detect merge conflict markers

### CLI Applications (app type)

When you create a project with `--app-type app`, the scaffold:

1. **Adds click dependency** - For building beautiful CLI applications
2. **Creates `__main__.py`** - Entry point for the application
3. **Configures console script** - Installable command-line tool via pip

The generated `__main__.py` includes a sample click-based CLI:

```python
import click

@click.command()
@click.option("--name", default="World", help="Name to greet.")
def main(name: str) -> None:
    """Simple CLI application."""
    click.echo(f"Hello, {name}!")
```

Configuration in `pyproject.toml`:

```toml
[project]
dependencies = [
    "click>=8.0.0",
]

[project.scripts]
myapp = "myapp.__main__:main"
```

This allows you to run your app in multiple ways:

```bash
myapp  # Direct command after uv sync/install
myapp --name Alice
python -m myapp  # Run as Python module
```

## Next Steps After Scaffold

1. **Install dependencies**:
   ```bash
   cd myproject
   uv sync
   ```
   This automatically installs `pre-commit` and other development tools.

2. **Activate virtual environment**:
   ```bash
   source .venv/bin/activate  # Unix/macOS
   # or
   .venv\Scripts\activate  # Windows
   ```

3. **Run tests** (if pytest was included):
   ```bash
   uv run pytest
   ```

4. **Run linters and formatters**:
   ```bash
   uv run ruff check .    # Lint
   uv run ruff format .   # Format
   ```

5. **Install pre-commit hooks** (if you used `--git` flag):
   ```bash
   pre-commit install
   ```

6. **Run pre-commit on all files**:
   ```bash
   pre-commit run --all-files
   ```

> **Note:** The `--git` flag during scaffold initializes a git repository. If you skipped it, you'll need to run `git init` before installing pre-commit hooks. If you didn't use `--git`, you can still install and run pre-commit manually.


## Development Workflow

### Daily Development

1. Write your code in `src/myproject/`
2. Write tests in `tests/`
3. Before committing, run:
   ```bash
   pre-commit run  # Runs on staged files
   ```

### Running Tools Manually

```bash
# Check for issues
uv run ruff check .

# Format code
uv run ruff format .

# Run tests
uv run pytest

# Run tests with coverage
uv run pytest --cov=myproject
```

## Migration from v0.x

If you were using the previous version of the scaffold (v0.x) with `python scaffold.py`, here's how to migrate:

### For existing users of `python scaffold.py`

**Option 1: Use uv run from source (immediate, no installation)**

```bash
cd /path/to/uv-py-scaffold
uv sync
uv run scaffold myproject
```

**Option 2: Install as package (recommended)**

```bash
uv pip install uv-py-scaffold
# Now you can use it anywhere
uv run scaffold myproject
# Or install it as a console script
uv pip install -e .
scaffold myproject  # Direct command
```

**What changed:**

- ✅ Same command-line interface and options
- ✅ Same generated project structure
- ✅ Same features (pytest, git, app types, etc.)
- ✅ Modern Python packaging standards
- ✅ Better integration with uv ecosystem
- ✅ Standard console script entry point
- ⚠️ Old `python scaffold.py` command no longer works

### For package maintainers

The scaffold is now a proper Python package with:

- Console script entry point: `scaffold`
- Package metadata in `pyproject.toml`
- Modern packaging with hatchling
- Installable via `uv pip install uv-py-scaffold`

## Requirements

- Python 3.9 or later
- uv (will be installed automatically if not present)

## Why This Scaffold?

### Traditional Python Project Setup (~30 minutes)

1. Create project directory
2. Set up virtual environment
3. Install dependencies manually
4. Configure pyproject.toml
5. Set up linters (flake8, black, isort)
6. Set up pre-commit hooks
7. Create test structure
8. Write .gitignore
9. Initialize git

### With This Scaffold (~2 minutes)

```bash
python scaffold.py myproject --pytest --git
cd myproject
uv sync
```

## Example Usage

### Minimal Project

```bash
python scaffold.py hello-world
cd hello-world
uv sync
uv run python -c "import hello_world; print(hello_world.__version__)"
```

### Python Version Specific

```bash
# Create project with Python 3.11
python scaffold.py my-project --python-version 3.11
cd my-project
uv sync
```

### CLI Application

```bash
# Create a CLI application
python scaffold.py greeter --app-type app
cd greeter
uv sync
greeter  # Run the CLI
greeter --name Alice  # Run with options
```

### Full-Featured Project

```bash
python scaffold.py api-server --pytest --git
cd api-server
uv sync
source .venv/bin/activate
uv run pytest  # Run tests
uv run ruff check .  # Lint
pre-commit run --all-files  # Run all hooks
```

## Extending the Scaffold

The scaffold is designed to be simple and focused. You can extend it by:

- Adding more pre-commit hooks in `generate_pre_commit_config()`
- Including additional tools (mypy, pytest-cov, etc.)
- Adding project-specific templates
- Creating framework-specific templates (Django, FastAPI, etc.)

## License

MIT
