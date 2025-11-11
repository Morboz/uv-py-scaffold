## ADDED Requirements
### Requirement: Console Script Entry Point
The system MUST provide a console script entry point for the scaffold command.

#### Scenario: Execute scaffold command
- **WHEN** user runs `scaffold myproject` (after installation)
- **THEN** the scaffold CLI is invoked
- **AND** all command-line arguments are parsed correctly
- **AND** a new project is created

#### Scenario: Execute via uv run
- **WHEN** user runs `uv run scaffold myproject`
- **THEN** the scaffold command is executed within the uv environment
- **AND** all arguments are passed to the CLI correctly

#### Scenario: Command-line interface
- **WHEN** user runs `scaffold --help`
- **THEN** the help message displays:
  - Usage: `scaffold [OPTIONS] NAME`
  - Description: Create a new Python project with uv, ruff, and pre-commit
  - Options: -o/--output, --pytest, --git, --python-version, --app-type, --yes/-y
  - Arguments: NAME (project name)

#### Scenario: Argument parsing
- **WHEN** user provides command-line arguments
- **THEN** all arguments are correctly parsed:
  - Positional: name (project name)
  - Optional: -o, --pytest, --git, --python-version, --app-type, --yes
  - Validated: project name format, output directory exists

#### Scenario: Exit codes
- **WHEN** scaffold command completes
- **THEN** it exits with:
  - Code 0: Successful project creation
  - Code 1: Error (invalid arguments, directory exists, validation failure)

#### Scenario: Error messages
- **WHEN** an error occurs during execution
- **THEN** a clear error message is displayed
- **AND** the message explains what went wrong
- **AND** suggested solutions are provided when applicable
