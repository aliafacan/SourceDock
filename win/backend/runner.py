"""Windows'ta winget'i shell kullanmadan çalıştıran küçük runner adapter'ı."""

from __future__ import annotations

import shutil
import subprocess
from typing import Any


class WindowsCommandRunner:
    """Winget için gerçek stdout/stderr ve exit code bilgisini korur."""

    def command_exists(self, command: str) -> bool:
        return shutil.which(command) is not None

    def run(self, command: list[str], timeout: int = 30) -> Any:
        return subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
            shell=False,
        )
