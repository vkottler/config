"""
A module for implementing lcov hooks.
"""

# built-in
from pathlib import Path
from typing import Any

# internal
from experimental_lowqa.edit import is_local_bin
from experimental_lowqa.userfs import PREFIX
from userfs.build import run_process
from userfs.config import ProjectSpecification

# third-party
from vcorelib.paths.context import in_dir


def post_fetch(
    root: Path,
    project: ProjectSpecification,
    _: dict[str, Any],
    __: dict[str, Any],
) -> None:
    """Project interaction."""

    if is_local_bin(project.repository):
        return

    with in_dir(project.location(root=root)):
        # Install.
        run_process(project.logger, ["make", f"PREFIX={PREFIX}", "install"])
