# Change: Add Python Project Scaffold

## Why
Creating a new Python project from scratch requires repetitive setup work: configuring project structure, setting up dependency management, configuring linting/formatting tools, and integrating pre-commit hooks. This scaffold will provide a standardized, one-command way to bootstrap a modern Python project with best practices built-in.

## What Changes
- Add a Python project scaffold command/script that creates a new project with:
  - `uv` for dependency management and packaging
  - `src/` layout for clean module organization
  - `ruff` configured for linting and formatting
  - `pre-commit` hooks for automated code quality checks
  - Basic project structure (README, pyproject.toml, etc.)
  - Optional: pytest for testing
  - Optional: Git repository initialization

## Impact
- Affected specs: `python-scaffold` capability
- Users can quickly create production-ready Python projects with modern tooling
- Standardizes project structure across teams
- Reduces setup time from ~30 minutes to ~2 minutes per project
- Ensures consistent code quality through pre-configured tools

## Notes
This creates a foundational scaffold that can be extended later with additional features like Docker, CI/CD templates, or framework-specific templates.
