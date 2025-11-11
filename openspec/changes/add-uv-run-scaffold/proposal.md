# Change: Add uv run scaffold Command Support

## Why

The current scaffold tool requires users to run it as a Python script directly:

```bash
python scaffold.py myproject --pytest --git
```

This approach has several limitations:
1. Users must have Python 3.9+ installed and available
2. Users need to navigate to the scaffold directory
3. The tool cannot leverage uv's environment management
4. Less discoverable - not integrated with the uv ecosystem
5. Requires manual Python execution rather than uv's modern tooling

By converting the scaffold into an installable package with console entry points, users can:

1. Install the scaffold once: `uv pip install uv-py-scaffold`
2. Use it anywhere: `uv run scaffold myproject --pytest --git`
3. Benefit from uv's environment management and caching
4. Enjoy better integration with the uv toolchain

## What Changes

### For the scaffold tool itself:
- Convert `scaffold.py` from a standalone script to a proper Python package
- Create package structure under `src/uv_py_scaffold/`
- Refactor code into appropriate modules:
  - `__init__.py` - Package initialization
  - `__main__.py` - Console script entry point
  - `cli.py` - Command-line interface
  - `generators.py` - Project file generation functions
  - `validators.py` - Name validation and input checking

### For users (usage changes):
**Before:**
```bash
cd /path/to/uv-py-scaffold
python scaffold.py myproject --pytest --git
```

**After:**
```bash
uv pip install uv-py-scaffold
uv run scaffold myproject --pytest --git
```

Or for development:
```bash
cd /path/to/uv-py-scaffold
uv sync
uv run scaffold myproject --pytest --git
```

### New package structure:
```
uv-py-scaffold/
├── pyproject.toml          # Add entry points
├── src/
│   └── uv_py_scaffold/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── generators.py
│       └── validators.py
├── README.md               # Update usage section
└── scaffold.py            # Remove (replaced by package)
```

### Configuration changes:
- Add `[project.scripts]` section to `pyproject.toml`
- Add `uv` as a dependency for testing/development
- Update README.md with new installation and usage instructions
- Add package metadata (name, version, description, etc.)

## Impact

### Affected specs:
1. **python-scaffold capability** - Core functionality remains the same, but internal structure changes
2. **cli-interface capability** - New console script entry point

### Affected code:
- Complete refactoring of `scaffold.py` into package structure
- Update `pyproject.toml` with package metadata and entry points
- Update `README.md` with new usage instructions

### Breaking changes:
- **YES** - The old `python scaffold.py` command will no longer work
- Users must migrate to `uv run scaffold` usage
- Clear migration path: Install package or use `uv run` from source

### Benefits:
- Modern Python packaging standards
- Better integration with uv ecosystem
- Improved discoverability
- Environment management via uv
- Standard console script entry point

### Non-goals:
- Changing the generated project structure (remains identical)
- Modifying the template generation logic
- Adding new scaffold features (out of scope)

## Migration Strategy

Users currently using the scaffold will need to:

1. **Option A - Use uv run from source (immediate, no installation):**
   ```bash
   cd /path/to/uv-py-scaffold
   uv sync
   uv run scaffold myproject
   ```

2. **Option B - Install as package (recommended):**
   ```bash
   uv pip install uv-py-scaffold
   scaffold myproject  # Or with uv run: uv run scaffold myproject
   ```

3. **Option C - Use as development dependency:**
   Add to project's development dependencies and use in Makefile/scripts
