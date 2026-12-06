"""Windows-only runtime setup for the existing GTK application.

The application keeps its Linux backend and UI unchanged.  On Windows the
only required adapter boundary is environment/path setup before importing the
existing entry point; GTK and PyGObject are supplied by MSYS2 UCRT64.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path


def configure(repo_root: Path) -> None:
    """Expose the repository to Python without changing application modules."""
    root = str(repo_root.resolve())
    current = os.environ.get("PYTHONPATH", "")
    paths = [part for part in current.split(os.pathsep) if part]
    if root not in paths:
        os.environ["PYTHONPATH"] = os.pathsep.join([root, *paths])
    if root not in sys.path:
        sys.path.insert(0, root)

