#!/usr/bin/env python3
"""Snap paket yöneticisi sağlayıcısı."""

from __future__ import annotations

import http.client
import json
import re
import os
import socket
from pathlib import Path

from sourcedock.core.models import (
    SOURCE_SNAP,
    UnifiedApplication,
)
from sourcedock.core.runner import CommandRunner
from sourcedock.core.errors import BackendError
from sourcedock.backend.scanner import (
    DesktopEntryScanner,
    _first_category,
    _snap_name_from_desktop,
)


def _dedupe_applications(applications: list[UnifiedApplication]) -> list[UnifiedApplication]:
    by_id: dict[str, UnifiedApplication] = {}
    for app in applications:
        by_id[app.id] = app
    return list(by_id.values())


class SnapProvider:
    """Sistemdeki Snap paketlerini yöneten ve listeleyen sağlayıcı."""

    source = SOURCE_SNAP
    LIST_TIMEOUT_SECONDS = 2

    def __init__(self, runner: CommandRunner, scanner: DesktopEntryScanner):
        self.runner = runner
        self.scanner = scanner

    def list_applications(self, *, include_updates: bool = True) -> list[UnifiedApplication]:
        if not self.runner.command_exists("snap"):
            return []

        snaps = self._snap_metadata()
        if not snaps:
            return []

        # Update discovery is optional for the installed-app list.  A stalled
        # snapd refresh query must never hide every installed Snap.
        if include_updates:
            try:
                update_names = self._update_names()
            except (BackendError, OSError):
                update_names = set()
        else:
            update_names = set()
        refresh_dates = self._snap_change_dates(set(snaps))
        # snapd's local API exposes the current revision's machine-readable
        # install/refresh timestamp in one inventory request.  This avoids
        # one store query per application and remains available even after
        # snapd has compacted the human-readable change journal.
        for snap_name, api_dates in self._snapd_local_dates(set(snaps)).items():
            dates = refresh_dates.setdefault(snap_name, {})
            if api_dates.get("refresh"):
                dates["refresh"] = api_dates["refresh"]
            if not dates.get("install") and api_dates.get("install"):
                dates["install"] = api_dates["install"]
        applications: list[UnifiedApplication] = []
        for entry in self.scanner.list_entries(
            ["/var/lib/snapd/desktop/applications", os.path.expanduser("~/.local/share/applications")]
        ):
            if not entry.visible:
                continue
            snap_name = entry.snap_name or _snap_name_from_desktop(entry)
            if not snap_name or snap_name not in snaps:
                continue
            version = snaps[snap_name]
            size_kib, installed_date, last_updated = self._get_snap_size_and_dates(
                snap_name, refresh_dates.get(snap_name, {})
            )
            applications.append(
                UnifiedApplication(
                    id=f"{SOURCE_SNAP}:{snap_name}:{Path(entry.path).name}",
                    name=entry.name,
                    source=SOURCE_SNAP,
                    version=version,
                    icon=entry.icon or "application-x-executable",
                    executable=entry.exec_command,
                    desktop_file=entry.path,
                    install_path=f"/snap/{snap_name}/current",
                    category=_first_category(entry.categories),
                    package_name=snap_name,
                    update_available=snap_name in update_names,
                    installed_size_kib=size_kib,
                    installed_date=installed_date,
                    last_updated=last_updated,
                )
            )

        for update_name in snaps:
            if update_name in snaps and not any(app.package_name == update_name for app in applications):
                version = snaps[update_name]
                size_kib, installed_date, last_updated = self._get_snap_size_and_dates(
                    update_name, refresh_dates.get(update_name, {})
                )
                applications.append(
                    UnifiedApplication(
                        id=f"{SOURCE_SNAP}:{update_name}",
                        name=update_name,
                        source=SOURCE_SNAP,
                        version=version,
                        icon="system-run",
                        executable=f"snap run {update_name}"
                        if os.path.exists(f"/snap/bin/{update_name}")
                        else "",
                        desktop_file="",
                        install_path=f"/snap/{update_name}/current",
                        category="System",
                        package_name=update_name,
                        update_available=update_name in update_names,
                        installed_size_kib=size_kib,
                        installed_date=installed_date,
                        last_updated=last_updated,
                    )
                )

        return _dedupe_applications(applications)

    def _snapd_local_dates(self, snap_names: set[str]) -> dict[str, dict[str, str]]:
        """Read snapd's local machine-readable inventory in one request."""
        if not snap_names:
            return {}
        try:
            connection = http.client.HTTPConnection("localhost", timeout=2)
            connection.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            connection.sock.settimeout(2)
            connection.sock.connect("/run/snapd.socket")
            connection.request("GET", "/v2/snaps")
            response = connection.getresponse()
            payload = json.loads(response.read().decode("utf-8"))
            connection.close()
        except (OSError, ValueError, TypeError, json.JSONDecodeError):
            return {}
        if response.status != 200 or not isinstance(payload, dict):
            return {}
        result = payload.get("result", [])
        if not isinstance(result, list):
            return {}
        dates: dict[str, dict[str, str]] = {}
        for item in result:
            if not isinstance(item, dict) or item.get("name") not in snap_names:
                continue
            timestamp = item.get("install-date")
            if not isinstance(timestamp, str):
                continue
            date = timestamp[:10]
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
                continue
            dates[item["name"]] = {"install": date, "refresh": date}
        return dates

    def _get_snap_size_and_dates(self, snap_name: str, dates: dict[str, str] | None = None) -> tuple[int | None, str, str]:
        size_kib: int | None = None
        installed_date = ""
        last_updated = ""

        dates = dates or {}
        installed_date = dates.get("install", "")
        last_updated = dates.get("refresh", "")

        snaps_dir = "/var/lib/snapd/snaps"
        if os.path.exists(snaps_dir):
            try:
                prefix = f"{snap_name}_"
                candidates = [
                    os.path.join(snaps_dir, f)
                    for f in os.listdir(snaps_dir)
                    if f.startswith(prefix) and f.endswith(".snap")
                ]
                if candidates:
                    latest = max(candidates, key=os.path.getmtime)
                    size_kib = os.path.getsize(latest) // 1024
            except Exception:
                pass

        return size_kib, installed_date, last_updated

    def _snap_change_dates(self, snap_names: set[str]) -> dict[str, dict[str, str]]:
        """Read snapd's local change journal once; never use store dates or inode times."""
        if not snap_names:
            return {}
        result = self.runner.run(["snap", "changes", "--abs-time"], timeout=5, check=False)
        if result.returncode != 0:
            return {}
        dates: dict[str, dict[str, str]] = {}
        for line in result.stdout.splitlines():
            # snapd's table is: id status spawn ready summary.  The summary is
            # localized (for example ``"wordcraft" snap'ini yükle.``), so do
            # not depend on the English words or on a particular column width.
            date_match = re.search(r"(\d{4}-\d{2}-\d{2})", line)
            if not date_match:
                continue
            names = re.findall(r"[\"']([A-Za-z0-9][A-Za-z0-9+.-]*)[\"']", line)
            names = [name for name in names if name in snap_names]
            if not names:
                continue
            lowered = line.casefold()
            if re.search(r"kaldır|remove|uninstall|sil", lowered):
                continue
            if re.search(r"yükle|kur|install", lowered):
                kind = "install"
            elif re.search(r"güncelle|refresh|update", lowered):
                kind = "refresh"
            else:
                # A change involving a named snap without an action word is
                # not evidence for either date (connect/disconnect, etc.).
                continue
            for name in names:
                current = dates.setdefault(name, {})
                if kind == "install":
                    old = current.get(kind)
                    if old is None or date_match.group(1) < old:
                        current[kind] = date_match.group(1)
                else:
                    old = current.get(kind)
                    if old is None or date_match.group(1) > old:
                        current[kind] = date_match.group(1)
        return dates

    def _snap_metadata(self) -> dict[str, str]:
        # Listing is read-only and must not hold the progressive application
        # scan open for the default command timeout.
        result = self.runner.run(["snap", "list"], timeout=self.LIST_TIMEOUT_SECONDS)
        if result.returncode != 0:
            raise BackendError(result.stderr or "Could not read installed Snap packages.")
        snaps: dict[str, str] = {}
        for index, line in enumerate(result.stdout.splitlines()):
            if index == 0 or not line.strip():
                continue
            parts = line.split()
            if len(parts) >= 2:
                snaps[parts[0]] = parts[1]
        return snaps

    def _update_names(self) -> set[str]:
        result = self.runner.run(["snap", "refresh", "--list"], timeout=5)
        if result.returncode != 0:
            return set()
        names: set[str] = set()
        for index, line in enumerate(result.stdout.splitlines()):
            if index == 0 or not line.strip() or line.lower().startswith("all snaps"):
                continue
            names.add(line.split()[0])
        return names
