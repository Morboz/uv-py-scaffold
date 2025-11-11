## 1. Package Structure Setup
- [ ] 1.1 Create src/ directory structure
- [ ] 1.2 Create src/uv_py_scaffold/ package directory
- [ ] 1.3 Create __init__.py with package metadata
- [ ] 1.4 Create __main__.py as console entry point

## 2. Code Refactoring
- [ ] 2.1 Extract CLI argument parsing to cli.py
- [ ] 2.2 Extract project generation functions to generators.py
- [ ] 2.3 Extract validation functions to validators.py
- [ ] 2.4 Update main() function to call CLI module
- [ ] 2.5 Update all import statements

## 3. Package Configuration
- [ ] 3.1 Add package metadata to pyproject.toml (name, version, description, authors)
- [ ] 3.2 Add [project.scripts] section with scaffold entry point
- [ ] 3.3 Add package dependencies (click for CLI apps)
- [ ] 3.4 Add uv to development dependencies

## 4. Testing
- [ ] 4.1 Test package installation with `uv pip install -e .`
- [ ] 4.2 Test console script execution: `scaffold --help`
- [ ] 4.3 Test `uv run scaffold` from source directory
- [ ] 4.4 Test project creation with all options
- [ ] 4.5 Verify generated projects are identical to before

## 5. Documentation Updates
- [ ] 5.1 Update README.md with new installation instructions
- [ ] 5.2 Update README.md with new usage examples
- [ ] 5.3 Add migration section for existing users
- [ ] 5.4 Update Quick Start section

## 6. Cleanup
- [ ] 6.1 Remove or move scaffold.py to legacy location
- [ ] 6.2 Update .gitignore if needed
- [ ] 6.3 Verify all tests pass
- [ ] 6.4 Run `uv run ruff check .` and fix any issues
- [ ] 6.5 Run `uv run ruff format .` to ensure formatting

## 7. Validation
- [ ] 7.1 Create a test project using `uv run scaffold test-project --yes`
- [ ] 7.2 Verify the generated project has correct structure
- [ ] 7.3 Run `uv sync` in generated project
- [ ] 7.4 Run `uv run pytest` if tests included
- [ ] 7.5 Run `uv run ruff check .` in generated project

## 8. Archive (After Completion)
- [ ] 8.1 Run openspec archive add-uv-run-scaffold --yes
- [ ] 8.2 Verify archived change passes validation
