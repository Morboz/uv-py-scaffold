"""Command-line interface for uv-py-scaffold."""

import argparse
import sys
from pathlib import Path

from uv_py_scaffold.generators import create_scaffold
from uv_py_scaffold.validators import validate_project_name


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
