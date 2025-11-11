## ADDED Requirements
### Requirement: Python Project Initialization
The system MUST provide a scaffold command that creates a new Python project with modern tooling and best practices.

#### Scenario: Create basic Python project
- **WHEN** user runs the scaffold command with project name
- **THEN** a new directory is created with src/ layout
- **AND** pyproject.toml is configured with uv settings
- **AND** a main module is created in src/

#### Scenario: Configure ruff for linting and formatting
- **WHEN** project is initialized
- **THEN** ruff is configured in pyproject.toml with:
  - Line length of 88 characters
  - Select pycodestyle (E, W) and pyflakes (F) rules
  - Enable import sorting (isort compatibility)
  - Enable automatic formatting (black compatibility)

#### Scenario: Set up pre-commit hooks
- **WHEN** project is initialized
- **THEN** .pre-commit-config.yaml is created with:
  - ruff hook for linting and formatting
  - trailing-whitespace hook
  - end-of-file-fixer hook
  - check-yaml hook (if applicable)

#### Scenario: Initialize git repository
- **WHEN** user chooses git initialization option
- **THEN** a git repository is initialized
- **AND** .gitignore is created (Python template)
- **AND** pre-commit hooks are installed

#### Scenario: Create project structure
- **WHEN** project is initialized
- **THEN** the following structure is created:
  ```
  project-name/
  ├── pyproject.toml
  ├── README.md
  ├── .gitignore
  ├── .pre-commit-config.yaml
  ├── src/
  │   └── project_name/
  │       └── __init__.py
  └── tests/
      └── test_main.py (optional)
  ```
