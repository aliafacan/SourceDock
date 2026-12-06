"""Backend boundary used by the Windows UI.

The real provider/backend can implement these methods and be passed to
``WindowsAppWindow``. No Linux/GTK module is imported here.
"""

from __future__ import annotations

from typing import Any, Protocol


class AppBackend(Protocol):
    def discover(self, query: str = "") -> list[dict[str, Any]]: ...
    def installed(self) -> list[dict[str, Any]]: ...
    def updates(self) -> list[dict[str, Any]]: ...
    def packages(self, query: str = "") -> list[dict[str, Any]]: ...
    def operations(self) -> list[dict[str, Any]]: ...


class EmptyBackend:
    """Safe default for the UI shell; never touches the host package system."""

    def discover(self, query: str = "") -> list[dict[str, Any]]:
        return []

    def installed(self) -> list[dict[str, Any]]:
        return []

    def updates(self) -> list[dict[str, Any]]:
        return []

    def packages(self, query: str = "") -> list[dict[str, Any]]:
        return []

    def operations(self) -> list[dict[str, Any]]:
        return []
