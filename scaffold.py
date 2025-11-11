#!/usr/bin/env python3
"""
Python Project Scaffold Tool

Creates a new Python project with:
- uv for dependency management
- src/ layout
- ruff for linting and formatting
- pre-commit hooks
"""

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path
from textwrap import dedent


def validate_project_name(name: str) -> str:
    """Validate and normalize the project name.

    Args:
        name: The proposed project name

    Returns:
        The normalized project name

    Raises:
        ValueError: If the name is invalid
    """
    if not name:
        raise ValueError("Project name cannot be empty")

    if not re.match(r"^[a-zA-Z_][a-zA-Z0-9_-]*$", name):
        raise ValueError(
            "Project name must start with a letter or underscore, "
            "and contain only letters, numbers, underscores, or hyphens"
        )

    return name


def to_module_name(name: str) -> str:
    """Convert project name to valid Python module name.

    Args:
        name: The project name

    Returns:
        The module name with hyphens replaced by underscores
    """
    return name.replace("-", "_").replace(".", "_")



def create_directory_structure(base_path: Path, module_name: str) -> None:
    """Create the basic directory structure.

    Args:
        base_path: The base directory where the project will be created
        module_name: The module name (with underscores instead of hyphens)
    """
    src_dir = base_path / "src" / module_name
    tests_dir = base_path / "tests"

    src_dir.mkdir(parents=True, exist_ok=True)
    tests_dir.mkdir(parents=True, exist_ok=True)


def generate_pyproject_toml(
    project_name: str,
    module_name: str,
    python_version: str = "3.9",
    include_pytest: bool = False,
    app_type: str = "lib",
) -> str:
    """Generate pyproject.toml content.

    Args:
        project_name: The name of the project
        module_name: The module name (with underscores)
        python_version: Python version requirement
        include_pytest: Whether to include pytest
        app_type: Either "lib" for library or "app" for executable

    Returns:
        The pyproject.toml content as a string
    """
    dependencies = ['    "pre-commit>=3.0.0",']
    entry_points = ""

    if include_pytest:
        dependencies.append('    "pytest>=7.0.0",')
        dependencies.append('    "pytest-cov>=4.0.0",')

    if app_type == "app":
        dependencies.append('    "click>=8.0.0",')
        entry_points = f"""

[project.scripts]
{project_name} = "{module_name}.__main__:main"
"""

    dependencies_str = "\n".join(dependencies)

    content = f"""[project]
name = "{project_name}"
version = "0.1.0"
description = ""
authors = [
    {{name = "Your Name", email = "your.email@example.com"}},
]
readme = "README.md"
requires-python = ">={python_version}"
dependencies = [
{dependencies_str}
]{entry_points}

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.ruff]
line-length = 88
target-version = "py39"

[tool.ruff.lint]
select = ["E", "W", "F", "I"]
ignore = []

[tool.ruff.lint.isort]
known-first-party = ["{module_name}"]

[tool.ruff.format]
quote-style = "double"
indent-style = "space"
skip-magic-trailing-comma = false
line-ending = "auto"

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py", "*_test.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = "-ra -q --strict-markers"
"""

    return dedent(content)


def generate_gitignore() -> str:
    """Generate .gitignore content for Python projects.

    Returns:
        The .gitignore content as a string
    """
    return dedent("""\
    # Byte-compiled / optimized / DLL files
    __pycache__/
    *.py[cod]
    *$py.class

    # C extensions
    *.so

    # Distribution / packaging
    .Python
    build/
    develop-eggs/
    dist/
    downloads/
    eggs/
    .eggs/
    lib/
    lib64/
    parts/
    sdist/
    var/
    wheels/
    *.egg-info/
    .installed.cfg
    *.egg
    MANIFEST

    # PyInstaller
    *.manifest
    *.spec

    # Installer logs
    pip-log.txt
    pip-delete-this-directory.txt

    # Unit test / coverage reports
    htmlcov/
    .tox/
    .nox/
    .coverage
    .coverage.*
    .cache
    nosetests.xml
    coverage.xml
    *.cover
    .hypothesis/
    .pytest_cache/

    # Translations
    *.mo
    *.pot

    # Django stuff:
    *.log
    local_settings.py
    db.sqlite3
    db.sqlite3-journal

    # Flask stuff:
    instance/
    .webassets-cache

    # Scrapy stuff:
    .scrapy

    # Sphinx documentation
    docs/_build/

    # PyBuilder
    target/

    # Jupyter Notebook
    .ipynb_checkpoints

    # IPython
    profile_default/
    ipython_config.py

    # pyenv
    .python-version

    # pipenv
    Pipfile.lock

    # PEP 582
    __pypackages__/

    # Celery stuff
    celerybeat-schedule
    celerybeat.pid

    # SageMath parsed files
    *.sage.py

    # Environments
    .env
    .venv
    env/
    venv/
    ENV/
    env.bak/
    venv.bak/

    # Spyder project settings
    .spyderproject
    .spyproject

    # Rope project settings
    .ropeproject

    # mkdocs documentation
    /site

    # mypy
    .mypy_cache/
    .dmypy.json
    dmypy.json

    # Pyre type checker
    .pyre/

    # uv
    .uv/

    # IDE
    .vscode/
    .idea/
    *.swp
    *.swo
""")


def generate_pre_commit_config() -> str:
    """Generate .pre-commit-config.yaml content.

    Returns:
        The .pre-commit-config.yaml content as a string
    """
    return dedent("""\
    repos:
    -   repo: https://github.com/astral-sh/ruff-pre-commit
        rev: v0.8.6
        hooks:
        -   id: ruff
            args: [--fix]
        -   id: ruff-format
    -   repo: https://github.com/pre-commit/pre-commit-hooks
        rev: v5.0.0
        hooks:
        -   id: trailing-whitespace
        -   id: end-of-file-fixer
        -   id: check-yaml
        -   id: check-added-large-files
        -   id: check-merge-conflict
""")


def generate_readme(project_name: str, app_type: str = "lib") -> str:
    """Generate README.md content.

    Args:
        project_name: The name of the project
        app_type: Either "lib" for library or "app" for executable

    Returns:
        The README.md content as a string
    """
    if app_type == "app":
        description = "A Python CLI application scaffolded with uv, ruff, and pre-commit."
        usage_section = f"""
    ## Usage

    After installation, you can run the application as a command:

    ```bash
    {project_name}  # Run with default options
    {project_name} --name Alice  # Run with custom options
    ```

    Or run it as a Python module:

    ```bash
    python -m {project_name.replace("-", "_")}
    ```
"""
        structure = f"""
    ```
    {project_name}/
    ├── pyproject.toml
    ├── README.md
    ├── .gitignore
    ├── .pre-commit-config.yaml
    ├── src/
    │   └── {project_name.replace("-", "_")}/
    │       ├── __init__.py
    │       └── __main__.py  # Entry point for CLI
    └── tests/
        └── test_main.py
    ```
"""
    else:
        description = "A Python project scaffolded with uv, ruff, and pre-commit."
        usage_section = ""
        structure = f"""
    ```
    {project_name}/
    ├── pyproject.toml
    ├── README.md
    ├── .gitignore
    ├── .pre-commit-config.yaml
    ├── src/
    │   └── {project_name.replace("-", "_")}/
    │       └── __init__.py
    └── tests/
        └── test_main.py
    ```
"""

    return dedent(f"""\
    # {project_name}

    {description}

    ## Features

    - **uv** for fast, reliable dependency management
    - **ruff** for linting and formatting
    - **pre-commit** hooks for automated code quality checks
    - **src/** layout for clean module organization

    ## Getting Started

    ### Install uv

    If you haven't installed uv yet:

    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

    ### Initialize the project

    ```bash
    uv sync
    ```

    ### Activate the virtual environment

    ```bash
    source .venv/bin/activate
    ```

    ### Run tests (if pytest is included)

    ```bash
    uv run pytest
    ```

    ### Run pre-commit on all files

    ```bash
    pre-commit run --all-files
    ```
{usage_section}    ## Development

    ### Running linters and formatters

    ```bash
    # Run ruff
    uv run ruff check .

    # Format with ruff
    uv run ruff format .
    ```

    ### Installing pre-commit hooks

    ```bash
    pre-commit install
    ```

    ## Project Structure

{structure}    ## License

    MIT
""")


def generate_init_py(module_name: str) -> str:
    """Generate __init__.py content.

    Args:
        module_name: The module name

    Returns:
        The __init__.py content as a string
    """
    return f'"""The {module_name} package."""\n\n__version__ = "0.1.0"\n'


def generate_main_py(module_name: str) -> str:
    """Generate __main__.py content for executable applications.

    Args:
        module_name: The module name

    Returns:
        The __main__.py content as a string
    """
    return dedent('''\
    """Main entry point for the application.

    This module is called when the application is executed as a module
    with `python -m` or when installed via pip with entry points.
    """

    import click


    @click.command()
    @click.option("--name", default="World", help="Name to greet.")
    def main(name: str) -> None:
        """Simple CLI application.

        Args:
            name: The name to greet
        """
        click.echo(f"Hello, {name}!")


    if __name__ == "__main__":
        main()
''')


def generate_test_main(module_name: str) -> str:
    """Generate test_main.py content.

    Args:
        module_name: The module name

    Returns:
        The test_main.py content as a string
    """
    template = dedent("""\
    import pytest

    from {module_name} import __version__


    def test_version():
        \"\"\"Test that the package has a version.\"\"\"
        assert __version__ == "0.1.0"


    def test_example():
        \"\"\"Example test.\"\"\"
        assert 1 + 1 == 2
""")
    return template.format(module_name=module_name)


def init_git_repo(base_path: Path) -> None:
    """Initialize a git repository and install pre-commit hooks.

    Args:
        base_path: The base directory of the project
    """
    try:
        subprocess.run(["git", "init"], cwd=base_path, check=True)
        subprocess.run(["git", "add", "."], cwd=base_path, check=True)
        subprocess.run(["pre-commit", "install"], cwd=base_path, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Warning: Git initialization failed: {e}", file=sys.stderr)
    except FileNotFoundError:
        print("Warning: Git or pre-commit not found. Skipping git initialization.", file=sys.stderr)


def create_scaffold(
    project_name: str,
    output_path: Path,
    python_version: str = "3.9",
    include_pytest: bool = False,
    init_git: bool = False,
    app_type: str = "lib",
) -> None:
    """Create the project scaffold.

    Args:
        project_name: The name of the project
        output_path: The path where the project will be created
        python_version: Python version requirement
        include_pytest: Whether to include pytest
        init_git: Whether to initialize a git repository
        app_type: Either "lib" for library or "app" for executable
    """
    project_path = output_path / project_name
    module_name = to_module_name(project_name)

    if project_path.exists():
        raise ValueError(f"Directory '{project_path}' already exists")

    print(f"Creating Python {app_type}: {project_name}")
    print(f"Output directory: {project_path}")

    create_directory_structure(project_path, module_name)

    (project_path / "pyproject.toml").write_text(
        generate_pyproject_toml(project_name, module_name, python_version, include_pytest, app_type)
    )

    (project_path / ".gitignore").write_text(generate_gitignore())

    (project_path / ".pre-commit-config.yaml").write_text(generate_pre_commit_config())

    (project_path / "README.md").write_text(generate_readme(project_name, app_type))

    (project_path / "src" / module_name / "__init__.py").write_text(
        generate_init_py(module_name)
    )

    if app_type == "app":
        (project_path / "src" / module_name / "__main__.py").write_text(
            generate_main_py(module_name)
        )

    if include_pytest:
        (project_path / "tests" / "test_main.py").write_text(
            generate_test_main(module_name)
        )

    if init_git:
        init_git_repo(project_path)

    print("\n✅ Project created successfully!")
    print(f"\n📋 Next steps:")
    print(f"  cd {project_name}")
    print(f"  uv sync  # Installs pre-commit automatically")

    if include_pytest:
        print(f"  uv run pytest  # Run tests")

    if app_type == "app":
        print(f"  uv run {project_name}  # Run the CLI application")
        print(f"  uv run {project_name} --name Alice  # Run with options")

    print(f"  source .venv/bin/activate  # or .venv\\Scripts\\activate on Windows")

    if init_git:
        print(f"\n🔧 Git & Pre-commit:")
        print(f"  pre-commit install  # Install pre-commit hooks (if not done automatically)")
        print(f"  pre-commit run --all-files  # Run pre-commit on all files")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Create a new Python project with uv, ruff, and pre-commit"
    )
    parser.add_argument(
        "name",
        help="Name of the project to create",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path.cwd(),
        help="Output directory (default: current directory)",
    )
    parser.add_argument(
        "--pytest",
        action="store_true",
        help="Include pytest for testing",
    )
    parser.add_argument(
        "--git",
        action="store_true",
        help="Initialize git repository and install pre-commit hooks",
    )
    parser.add_argument(
        "--python-version",
        default="3.9",
        help="Python version requirement (default: 3.9)",
    )
    parser.add_argument(
        "--app-type",
        choices=["lib", "app"],
        default="lib",
        help="Type of project to create: 'lib' for library, 'app' for executable (default: lib)",
    )
    parser.add_argument(
        "--yes",
        "-y",
        action="store_true",
        help="Skip confirmation prompt",
    )

    args = parser.parse_args()

    try:
        project_name = validate_project_name(args.name)

        if not args.yes and not args.output.exists():
            response = input(
                f"Create project '{project_name}' in '{args.output}/{project_name}'? [y/N] "
            )
            if response.lower() not in ("y", "yes"):
                print("Aborted.")
                sys.exit(1)

        create_scaffold(
            project_name,
            args.output,
            python_version=args.python_version,
            include_pytest=args.pytest,
            init_git=args.git,
            app_type=args.app_type,
        )

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
