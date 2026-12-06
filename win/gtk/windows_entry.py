"""Windows entry point for the unchanged GTK application."""

from __future__ import annotations

import runpy
from pathlib import Path

from .windows_adapter import configure


def main() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    configure(repo_root)
    runpy.run_path(str(repo_root / "main.py"), run_name="__main__")


if __name__ == "__main__":
    main()

