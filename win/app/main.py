"""Run with ``python -m win.app.main`` on Windows."""

from __future__ import annotations

from win.backend import WingetProvider, WindowsCommandRunner
from win.ui.backend import AppBackend
from win.ui.window import WindowsAppWindow


def run(backend: AppBackend | None = None) -> None:
    """Start the shell; production integrations inject their backend here."""
    WindowsAppWindow(backend=backend).run()


class WingetAppBackend:
    """Adapt the provider's domain models to the Windows UI protocol."""

    def __init__(self) -> None:
        self.provider = WingetProvider(WindowsCommandRunner())

    def discover(self, query: str = "") -> list[dict[str, str]]:
        return [item.__dict__ for item in self.provider.search_store(query)]

    def installed(self) -> list[dict[str, str]]:
        return [item.__dict__ for item in self.provider.list_applications()]

    def updates(self) -> list[dict[str, str]]:
        return [item.__dict__ for item in self.provider.list_applications() if item.update_available]

    def packages(self, query: str = "") -> list[dict[str, str]]:
        return self.discover(query)

    def operations(self) -> list[dict[str, str]]:
        return []


if __name__ == "__main__":
    run(WingetAppBackend())
