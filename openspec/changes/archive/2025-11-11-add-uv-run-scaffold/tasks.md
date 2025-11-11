## 1. Package Structure Setup
- [x] 1.1 Create src/ directory structure
- [x] 1.2 Create src/uv_py_scaffold/ package directory
- [x] 1.3 Create __init__.py with package metadata
- [x] 1.4 Create __main__.py as console entry point

## 2. Code Refactoring
- [x] 2.1 Extract CLI argument parsing to cli.py
- [x] 2.2 Extract project generation functions to generators.py
- [x] 2.3 Extract validation functions to validators.py
- [x] 2.4 Update main() function to call CLI module
- [x] 2.5 Update all import statements

## 3. Package Configuration
- [x] 3.1 Add package metadata to pyproject.toml (name, version, description, authors)
- [x] 3.2 Add [project.scripts] section with scaffold entry point
- [x] 3.3 Add package dependencies (click for CLI apps)
- [x] 3.4 Add uv to development dependencies

## 4. Testing
- [x] 4.1 Test package installation with `uv pip install -e .`
- [x] 4.2 Test console script execution: `scaffold --help`
- [x] 4.3 Test `uv run scaffold` from source directory
- [x] 4.4 Test project creation with all options
- [x] 4.5 Verify generated projects are identical to before

## 5. Documentation Updates
- [x] 5.1 Update README.md with new installation instructions
- [x] 5.2 Update README.md with new usage examples
- [x] 5.3 Add migration section for existing users
- [x] 5.4 Update Quick Start section

## 6. Cleanup
- [x] 6.1 Remove or move scaffold.py to legacy location
- [x] 6.2 Update .gitignore if needed
- [x] 6.3 Verify all tests pass
- [x] 6.4 Run `uv run ruff check .` and fix any issues
- [x] 6.5 Run `uv run ruff format .` to ensure formatting

## 7. Validation
- [x] 7.1 Create a test project using `uv run scaffold test-project --yes`
- [x] 7.2 Verify the generated project has correct structure
- [x] 7.3 Run `uv sync` in generated project
- [x] 7.4 Run `uv run pytest` if tests included
- [x] 7.5 Run `uv run ruff check .` in generated project

## 8. Archive (After Completion)
- [x] 8.1 Run openspec archive add-uv-run-scaffold --yes
- [x] 8.2 Verify archived change passes validation
