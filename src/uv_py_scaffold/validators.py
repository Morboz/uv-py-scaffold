"""Validation functions for the scaffold tool."""

import re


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
