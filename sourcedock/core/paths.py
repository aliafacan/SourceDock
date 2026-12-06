"""User-owned storage locations; importing this module creates no directories."""

import os
from pathlib import Path
import sys


def config_directory() -> Path:
    if sys.platform == "win32":
        return Path(os.environ.get("APPDATA", Path.home() / "AppData/Roaming")) / "SourceDock"
    # Keep the historical Linux settings location for backwards compatibility.
    return Path.home() / ".config" / "sourcedock"


def cache_directory() -> Path:
    if sys.platform == "win32":
        return Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData/Local")) / "SourceDock" / "cache"
    return Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "sourcedock"
