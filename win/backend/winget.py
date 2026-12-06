"""winget tabanlı Windows paket yöneticisi backend'i."""

from __future__ import annotations

import re
from typing import Any

from sourcedock.backend.base_native import BaseNativeProvider
from sourcedock.core.errors import BackendError
from sourcedock.core.models import PackageInfo, StoreResult, UnifiedApplication

SOURCE_WINGET = "winget"
_IDENTIFIER = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,255}$")
_SEPARATOR = re.compile(r"^\s*-{2,}(?:\s+-{2,})*\s*$")


def _text(value: Any) -> str:
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return str(value or "")


def _exit_code_text(code: Any) -> str:
    """Windows signed exit code'un hem decimal hem HRESULT biçimini gösterir."""
    try:
        signed = int(code)
    except (TypeError, ValueError):
        return str(code)
    unsigned = signed & 0xFFFFFFFF
    return f"{signed} (0x{unsigned:08X})"


def _table_rows(output: Any) -> list[dict[str, str]]:
    lines = [line.rstrip("\r") for line in _text(output).splitlines()]
    header_index = next(
        (i for i, line in enumerate(lines) if re.search(r"\bName\b", line) and re.search(r"\bId\b", line)),
        None,
    )
    if header_index is None:
        return []
    header = lines[header_index]
    columns = [(m.group().lower(), m.start()) for m in re.finditer(r"\S+", header)]
    starts = [start for _, start in columns]
    names = [name for name, _ in columns]
    row_start = header_index + 1
    while row_start < len(lines) and (not lines[row_start].strip() or _SEPARATOR.match(lines[row_start])):
        row_start += 1
    rows: list[dict[str, str]] = []
    for line in lines[row_start:]:
        if not line.strip() or _SEPARATOR.match(line):
            continue
        values = [line[start:(starts[i + 1] if i + 1 < len(starts) else len(line))].strip()
                  for i, start in enumerate(starts)]
        if len(values) == len(names) and values[0]:
            rows.append(dict(zip(names, values, strict=False)))
    return rows


def parse_search_output(output: Any) -> list[StoreResult]:
    return [StoreResult(row.get("name", ""), row["id"], "", SOURCE_WINGET,
                        row.get("version", ""), row.get("source", "winget"))
            for row in _table_rows(output) if row.get("id")]


def parse_package_output(output: Any, updates: Any = "") -> list[PackageInfo]:
    update_rows = {row.get("id"): row for row in _table_rows(updates)}
    packages: list[PackageInfo] = []
    for row in _table_rows(output):
        package_id = row.get("id", "")
        if not package_id:
            continue
        update = update_rows.get(package_id, {})
        available = str(update.get("available", update.get("version", ""))).strip()
        new_version = available.split()[-1] if available else ""
        packages.append(PackageInfo(
            name=package_id, version=row.get("version", ""), installed_size_kib=None,
            description=row.get("name", ""), update_available=bool(update),
            new_version=new_version,
        ))
    return packages


class WingetProvider(BaseNativeProvider):
    """Windows Package Manager sağlayıcısı."""

    source = SOURCE_WINGET
    display_name = "winget"

    def __init__(self, runner: Any):
        super().__init__(runner, None)

    def is_available(self) -> bool:
        return bool(self.runner.command_exists("winget"))

    def _require_winget(self) -> None:
        if not self.is_available():
            raise BackendError("winget bulunamadı. Windows App Installer'ı yükleyip PATH'i yenileyin.")

    @staticmethod
    def _validate_identifier(package: str) -> str:
        if not isinstance(package, str) or not _IDENTIFIER.fullmatch(package):
            raise BackendError("Geçersiz winget paket kimliği.")
        return package

    @staticmethod
    def _common_args() -> list[str]:
        return ["--accept-source-agreements", "--disable-interactivity"]

    def _run(self, command: list[str], *, timeout: int = 120) -> Any:
        self._require_winget()
        try:
            result = self.runner.run(command, timeout=timeout)
        except FileNotFoundError as exc:
            raise BackendError("winget çalıştırılamadı; Windows App Installer mevcut değil.") from exc
        if getattr(result, "returncode", 1) != 0:
            stderr = _text(getattr(result, "stderr", "")).strip()
            stdout = _text(getattr(result, "stdout", "")).strip()
            detail = stderr or stdout or "bilinmeyen hata"
            raise BackendError(
                f"winget komutu başarısız oldu (çıkış kodu {_exit_code_text(result.returncode)}): {detail}"
            )
        return result

    def search_store(self, query: str) -> list[StoreResult]:
        if not isinstance(query, str) or not query.strip():
            return []
        result = self._run(["winget", "search", query.strip(), *self._common_args()], timeout=60)
        return parse_search_output(result.stdout)

    def list_all_packages(self, *, include_updates: bool = True) -> list[PackageInfo]:
        result = self._run(["winget", "list", *self._common_args()], timeout=90)
        updates = ""
        if include_updates:
            updates = self._run(["winget", "upgrade", *self._common_args()], timeout=90).stdout
        return parse_package_output(result.stdout, updates)

    def list_applications(self, *, include_updates: bool = True) -> list[UnifiedApplication]:
        return [UnifiedApplication(
            id=f"{SOURCE_WINGET}:{package.name}", name=package.description or package.name,
            source=SOURCE_WINGET, version=package.version, package_name=package.name,
            update_available=package.update_available, update_note=package.new_version,
        ) for package in self.list_all_packages(include_updates=include_updates)]

    def install_command(self, package: str) -> list[str]:
        package = self._validate_identifier(package)
        return ["winget", "install", "--id", package, "--exact", *self._common_args(), "--accept-package-agreements"]

    def update_command(self, package: str) -> list[str]:
        package = self._validate_identifier(package)
        return ["winget", "upgrade", "--id", package, "--exact", *self._common_args(), "--accept-package-agreements"]

    def update_all_command(self) -> list[str]:
        return ["winget", "upgrade", "--all", *self._common_args(), "--accept-package-agreements"]

    def remove_command(self, package: str, purge: bool = False) -> list[str]:
        del purge
        package = self._validate_identifier(package)
        return ["winget", "uninstall", "--id", package, "--exact", *self._common_args()]

    def refresh_cache_command(self) -> list[str]:
        return ["winget", "source", "update", *self._common_args()]

    def install(self, package: str) -> Any:
        return self._run(self.install_command(package), timeout=600)

    def update(self, package: str) -> Any:
        return self._run(self.update_command(package), timeout=600)

    def remove(self, package: str) -> Any:
        return self._run(self.remove_command(package), timeout=600)

    def update_all(self) -> Any:
        return self._run(self.update_all_command(), timeout=1800)
