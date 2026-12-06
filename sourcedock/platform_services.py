"""Lazy platform service factories used by the shared GTK UI."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class PlatformCapabilities:
    """Feature flags exposed to the unchanged UI surface."""

    platform: str
    sources: frozenset[str]
    supported_actions: frozenset[str]

    def supports(self, action: str) -> bool:
        return action in self.supported_actions


def is_windows() -> bool:
    return os.name == "nt"


def is_elevated() -> bool:
    """Return elevation state without emulating POSIX APIs on Windows."""
    if is_windows():
        try:
            import ctypes

            return bool(ctypes.windll.shell32.IsUserAnAdmin())
        except (AttributeError, OSError):
            return False
    return os.geteuid() == 0


def create_application_registry(**kwargs: Any) -> Any:
    """Create the platform application service, importing providers lazily."""
    if is_windows():
        from win.backend.registry import WindowsApplicationRegistry

        return WindowsApplicationRegistry(**kwargs)
    from sourcedock.backend.manager import ApplicationRegistry

    return ApplicationRegistry(**kwargs)


def create_store_registry(**kwargs: Any) -> Any:
    """Create the platform store service, importing providers lazily."""
    if is_windows():
        from win.backend.registry import WindowsStoreRegistry

        return WindowsStoreRegistry(**kwargs)
    from sourcedock.store.registry import StoreRegistry

    return StoreRegistry(**kwargs)


def application_capabilities(registry: Any | None = None) -> PlatformCapabilities:
    if registry is not None and hasattr(registry, "capabilities"):
        return registry.capabilities
    return PlatformCapabilities(
        platform="windows" if is_windows() else "linux",
        sources=frozenset(),
        supported_actions=frozenset(),
    )


def store_capabilities(registry: Any | None = None) -> PlatformCapabilities:
    if registry is not None and hasattr(registry, "capabilities"):
        return registry.capabilities
    return application_capabilities(registry)

