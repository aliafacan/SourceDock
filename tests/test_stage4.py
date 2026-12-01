#!/usr/bin/env python3
"""Aşama 4 (Yeni Paket Formatları) birim ve entegrasyon testleri."""

import glob
import json
import os
from pathlib import Path
import stat
import tarfile
import tempfile
import unittest
import zipfile

from sourcedock.core.models import SOURCE_PORTABLE, LocalPackageInfo, UnifiedApplication
from sourcedock.core.runner import CommandRunner
from sourcedock.backend.local_packages import (
    detect_package_format,
    inspect_local_package,
    inspect_deb,
    inspect_archive,
    inspect_flatpakref,
    install_local_archive,
)
from sourcedock.backend.portable import (
    PortableProvider,
    find_portable_app,
    load_portable_registry,
    register_portable_app,
    unregister_portable_app,
)
from sourcedock.backend.manager import ApplicationRegistry


class TestStage4FormatDetection(unittest.TestCase):
    def test_detect_package_format(self):
        self.assertEqual(detect_package_format("test.deb"), "deb")
        self.assertEqual(detect_package_format("app.AppImage"), "appimage")
        self.assertEqual(detect_package_format("archive.tar.gz"), "archive")
        self.assertEqual(detect_package_format("archive.tar.xz"), "archive")
        self.assertEqual(detect_package_format("archive.zip"), "archive")
        self.assertEqual(detect_package_format("repo.flatpakref"), "flatpakref")
        self.assertEqual(detect_package_format("bundle.flatpak"), "flatpak")
        self.assertEqual(detect_package_format("fedora.rpm"), "rpm")
        self.assertIsNone(detect_package_format("unknown.txt"))


class TestDebInspection(unittest.TestCase):
    def test_inspect_real_deb(self):
        explicit = os.environ.get("SOURCEDOCK_TEST_DEB")
        deb_candidates = [explicit] if explicit else sorted(glob.glob("packaging/sourcedock_*_all.deb"))
        if not deb_candidates:
            self.skipTest("Deb dosyası bulunamadı.")
        deb_path = deb_candidates[-1]
        runner = CommandRunner()
        info = inspect_local_package(runner, deb_path)
        self.assertEqual(info.format, "deb")
        self.assertEqual(info.name, "sourcedock")
        version = runner.run(["dpkg-deb", "--field", deb_path, "Version"], check=True).stdout.strip()
        self.assertEqual(info.version, version)
        self.assertEqual(info.architecture, "all")
        self.assertGreater(info.size_bytes, 0)
        self.assertTrue(len(info.description) > 0)


class TestFlatpakrefInspection(unittest.TestCase):
    def test_inspect_flatpakref(self):
        with tempfile.NamedTemporaryFile("w", suffix=".flatpakref", delete=False) as tf:
            tf.write(
                "[Flatpak Ref]\n"
                "Name=org.test.SampleApp\n"
                "Title=Sample Application\n"
                "Branch=stable\n"
                "Comment=A sample test application\n"
                "Description=Detailed long description of sample app\n"
                "Url=https://flathub.org/repo/\n"
            )
            temp_path = tf.name

        try:
            info = inspect_flatpakref(temp_path)
            self.assertEqual(info.format, "flatpakref")
            self.assertEqual(info.name, "Sample Application")
            self.assertEqual(info.version, "stable")
            self.assertEqual(info.summary, "A sample test application")
            self.assertEqual(info.extra_info.get("remote_url"), "https://flathub.org/repo/")
        finally:
            os.remove(temp_path)


class TestArchiveInstallationAndPortableProvider(unittest.TestCase):
    def test_archive_prefers_desktop_entry_for_the_main_executable_and_its_icon(self):
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {"XDG_DATA_HOME": directory}):
            root = Path(directory)
            package = root / "Reader.zip"
            with zipfile.ZipFile(package, "w") as archive:
                archive.writestr("reader", "#!/bin/sh\nexit 0\n")
                archive.writestr("a-helper.desktop", "[Desktop Entry]\nName=Helper\nExec=helper\n")
                archive.writestr(
                    "share/applications/org.example.Reader.desktop",
                    "[Desktop Entry]\nName=Reader\nExec=/opt/example/reader %U\nIcon=reader-mark\n",
                )
                archive.writestr("share/icons/reader-mark.svg", b"declared icon")
                archive.writestr("reader.png", b"wrong icon" * 100)

            runner = CommandRunner()
            install_local_archive(runner, str(package), extract_dir=str(root / "apps"))
            app = PortableProvider(runner).list_applications()[0]
            self.assertEqual(app.name, "Reader")
            self.assertEqual(Path(app.icon).read_bytes(), b"declared icon")
            shortcut = Path(app.desktop_file).read_text()
            self.assertIn("StartupWMClass=org.example.Reader", shortcut)
            self.assertIn(f'Exec="{app.executable}" %U', shortcut)

    def test_gecko_archive_repairs_old_generated_window_identity_and_missing_icon(self):
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {"XDG_DATA_HOME": directory}):
            root = Path(directory)
            package = root / "Browser.zip"
            with zipfile.ZipFile(package, "w") as archive:
                archive.writestr("browser", "#!/bin/sh\nexit 0\n")
                archive.writestr("app/application.ini", "[App]\nName=Browser\nRemotingName=ReaderSuite\n[Gecko]\n")
                archive.writestr("icons/logo.png", b"browser icon")

            runner = CommandRunner()
            install_local_archive(runner, str(package), extract_dir=str(root / "apps"))
            provider = PortableProvider(runner)
            app = provider.list_applications()[0]
            shortcut = Path(app.desktop_file)
            original = shortcut.read_text()
            self.assertIn("StartupWMClass=ReaderSuite", original)
            Path(app.icon).unlink()
            shortcut.write_text(original.replace("StartupWMClass=ReaderSuite", "StartupWMClass=browser"))

            repaired = provider.list_applications()[0]
            self.assertEqual(shortcut.read_text(), original)
            self.assertEqual(Path(repaired.icon).read_bytes(), b"browser icon")

    def test_zotero_launcher_uses_case_sensitive_window_identity(self):
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {"XDG_DATA_HOME": directory}):
            root = Path(directory)
            package = root / "Zotero-10.0.8.zip"
            with zipfile.ZipFile(package, "w") as archive:
                archive.writestr("Zotero_linux-x86_64/zotero", "#!/bin/sh\nexit 0\n")
                archive.writestr("Zotero_linux-x86_64/icons/icon128.png", b"fixture")

            runner = CommandRunner()
            install_local_archive(runner, str(package), extract_dir=str(root / "apps"))
            provider = PortableProvider(runner)
            app = provider.list_applications()[0]
            shortcut = Path(app.desktop_file)
            original = shortcut.read_text()
            self.assertIn("StartupWMClass=Zotero", original)

            shortcut.write_text(original.replace("StartupWMClass=Zotero", "StartupWMClass=zotero"))
            provider.list_applications()
            self.assertEqual(shortcut.read_text(), original)

    @staticmethod
    def _write_asar(path: Path, members: dict[str, bytes]) -> None:
        import struct

        files = {}
        offset = 0
        payload = bytearray()
        for name, data in members.items():
            files[name] = {"size": len(data), "offset": str(offset)}
            payload.extend(data)
            offset += len(data)
        header = json.dumps({"files": files}, separators=(",", ":")).encode("utf-8")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(
            struct.pack("<4I", 4, len(header) + 8, len(header) + 4, len(header))
            + header
            + payload
        )

    def test_packaged_electron_archive_extracts_asar_metadata_and_icon(self):
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {"XDG_DATA_HOME": directory}):
            root = Path(directory)
            archive_root = root / "payload" / "Antigravity-x64"
            executable = archive_root / "antigravity"
            executable.parent.mkdir(parents=True)
            executable.write_text("#!/bin/sh\nexit 0\n")
            executable.chmod(0o755)
            self._write_asar(
                archive_root / "resources/app.asar",
                {
                    "package.json": json.dumps(
                        {"name": "antigravity", "productName": "Antigravity", "version": "2.36.0"}
                    ).encode(),
                    "icon.png": b"\x89PNG\r\n\x1a\nlauncher-artwork",
                },
            )
            package = root / "Antigravity.tar.gz"
            with tarfile.open(package, "w:gz") as tar:
                tar.add(root / "payload", arcname="Antigravity")

            install_local_archive(CommandRunner(), str(package), extract_dir=str(root / "apps"))
            app = PortableProvider(CommandRunner()).list_applications()[0]
            self.assertEqual(app.name, "Antigravity")
            self.assertEqual(app.version, "2.36.0")
            self.assertEqual(Path(app.icon).read_bytes(), b"\x89PNG\r\n\x1a\nlauncher-artwork")
            desktop = Path(app.desktop_file).read_text()
            self.assertIn(" --class=sourcedock-portable-antigravity %U", desktop)
            self.assertIn("StartupWMClass=antigravity", desktop)
            shortcut = Path(app.desktop_file)
            shortcut.write_text(desktop.replace("StartupWMClass=antigravity", "StartupWMClass=Antigravity"))
            PortableProvider(CommandRunner()).list_applications()
            self.assertIn("StartupWMClass=antigravity", shortcut.read_text())

    def test_electron_archive_uses_product_artwork_and_window_identity(self):
        import json
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {"XDG_DATA_HOME": directory}):
            root = Path(directory)
            archive = root / "Antigravity IDE.zip"
            prefix = "Antigravity IDE/"
            with zipfile.ZipFile(archive, "w") as package:
                package.writestr(prefix + "antigravity-ide", "#!/bin/sh\nexit 0\n")
                package.writestr(prefix + "resources/app/product.json", json.dumps({"nameShort": "Antigravity IDE", "applicationName": "antigravity-ide"}))
                package.writestr(prefix + "resources/app/resources/linux/code.png", b"product-artwork")
                package.writestr(prefix + "resources/app/extensions/unrelated/icon.svg", b"x" * 10000)
            runner = CommandRunner()
            install_local_archive(runner, str(archive), extract_dir=str(root / "apps"))
            app = PortableProvider(runner).list_applications()[0]
            self.assertEqual(app.name, "Antigravity IDE")
            self.assertEqual(Path(app.icon).read_bytes(), b"product-artwork")
            self.assertTrue(Path(app.icon).is_absolute())
            desktop = Path(app.desktop_file).read_text()
            self.assertIn("StartupWMClass=Antigravity IDE", desktop)
            self.assertIn(" --class=sourcedock-portable-antigravity_ide %U", desktop)
            self.assertIn(f"Icon={app.icon}", desktop)
            from sourcedock.backend.portable import repair_portable_launcher
            shortcut = Path(app.desktop_file)
            shortcut.write_text(desktop.replace(" --class=sourcedock-portable-antigravity_ide", "")
                                .replace("StartupWMClass=Antigravity IDE", "StartupWMClass=Antigravity-ide"))
            self.assertTrue(repair_portable_launcher(app))
            self.assertIn(" --class=sourcedock-portable-antigravity_ide %U", shortcut.read_text())
            self.assertIn("StartupWMClass=Antigravity IDE", shortcut.read_text())
            self.assertFalse(repair_portable_launcher(app))
            unmanaged = shortcut.read_text().replace("X-SourceDock-Managed=true", "X-SourceDock-Managed=false")
            shortcut.write_text(unmanaged)
            self.assertFalse(repair_portable_launcher(app))
            self.assertEqual(shortcut.read_text(), unmanaged)

    def test_icon_copy_failure_uses_final_path_instead_of_staging(self):
        from unittest.mock import patch
        from sourcedock.backend.local_packages import _install_archive_icon

        with tempfile.TemporaryDirectory() as directory:
            icon = Path(directory) / "logo.png"
            icon.write_bytes(b"fixture")
            with patch("sourcedock.backend.local_packages.shutil.copy2", side_effect=OSError("read only")):
                self.assertEqual(
                    _install_archive_icon(str(icon), "demo", fallback_path="/final/app/logo.png"),
                    "/final/app/logo.png",
                )

    def test_archive_icon_selection_ignores_screenshots(self):
        from sourcedock.backend.local_packages import _find_archive_icon

        with tempfile.TemporaryDirectory() as tmp_root:
            root = Path(tmp_root)
            (root / "screenshot.png").write_bytes(b"x" * 10000)
            (root / "logo.png").write_bytes(b"x")
            self.assertEqual(_find_archive_icon(root, "antigravity_ide"), str(root / "logo.png"))

    def test_archive_lifecycle(self):
        runner = CommandRunner()
        with tempfile.TemporaryDirectory() as tmp_root:
            orig_xdg = os.environ.get("XDG_DATA_HOME")
            os.environ["XDG_DATA_HOME"] = tmp_root
            try:
                archive_path = os.path.join(tmp_root, "super-editor-1.5.0-linux.tar.gz")
                with tarfile.open(archive_path, "w:gz") as tar:
                    # 1. Executable script
                    bin_data = b"#!/bin/bash\necho 'hello from editor'\n"
                    ti = tarfile.TarInfo(name="super-editor/bin/super-editor")
                    ti.size = len(bin_data)
                    ti.mode = 0o755
                    import io

                    tar.addfile(ti, io.BytesIO(bin_data))

                    # 2. Bundled desktop metadata and application icon
                    desktop_data = (
                        b"[Desktop Entry]\nName=Super Editor\nType=Application\n"
                        b"StartupWMClass=super-editor-window\n"
                    )
                    ti2 = tarfile.TarInfo(name="super-editor/super-editor.desktop")
                    ti2.size = len(desktop_data)
                    tar.addfile(ti2, io.BytesIO(desktop_data))
                    icon_data = b"png-test-icon"
                    ti3 = tarfile.TarInfo(name="super-editor/logo.png")
                    ti3.size = len(icon_data)
                    tar.addfile(ti3, io.BytesIO(icon_data))

                # İnceleme testi
                info = inspect_local_package(runner, archive_path)
                self.assertEqual(info.format, "archive")
                self.assertIn("Super Editor", info.name)

                # Kurulum testi
                extract_target_base = os.path.join(tmp_root, "installed_apps")
                app_dir, exec_path = install_local_archive(
                    runner,
                    archive_path,
                    extract_dir=extract_target_base,
                    create_desktop=True,
                )
                self.assertTrue(os.path.isdir(app_dir))
                self.assertTrue(os.path.isfile(exec_path))
                self.assertTrue(os.access(exec_path, os.X_OK))

                # Provider listeleme testi
                provider = PortableProvider(runner)
                apps = provider.list_applications()
                installed = [a for a in apps if "super_editor" in a.id or "super editor" in a.name.lower()]
                self.assertTrue(len(installed) >= 1)
                app = installed[0]
                self.assertEqual(app.source, SOURCE_PORTABLE)
                self.assertEqual(find_portable_app("Super Editor").id, app.id)
                self.assertIsNone(find_portable_app("Missing Application"))
                desktop_text = Path(app.desktop_file).read_text(encoding="utf-8")
                self.assertIn("StartupWMClass=super-editor-window", desktop_text)
                self.assertIn(f"Icon={app.icon}", desktop_text)
                self.assertTrue(Path(app.icon).is_file())

                # Kaldırma testi
                provider.remove(app)
                self.assertFalse(os.path.exists(app_dir))
            finally:
                if orig_xdg is not None:
                    os.environ["XDG_DATA_HOME"] = orig_xdg
                else:
                    os.environ.pop("XDG_DATA_HOME", None)


class TestApplicationRegistryIntegration(unittest.TestCase):
    def test_registry_has_portable_provider(self):
        registry = ApplicationRegistry()
        sources = [p.source for p in registry.providers]
        self.assertIn(SOURCE_PORTABLE, sources)

    def test_archive_can_offer_native_replacement_without_matching_portable_apps(self):
        from unittest.mock import patch

        registry = ApplicationRegistry.__new__(ApplicationRegistry)
        snapshot = type("Snapshot", (), {})()
        snapshot.applications = [
            UnifiedApplication(
                id="apt:antigravity",
                name="Antigravity IDE",
                source="apt",
                version="2.5.5",
                package_name="antigravity",
            ),
            UnifiedApplication(
                id="portable:antigravity_ide",
                name="Antigravity IDE",
                source=SOURCE_PORTABLE,
                version="2.6.0",
            ),
        ]
        info = LocalPackageInfo(
            file_path="/tmp/Antigravity IDE.tar.gz",
            format="archive",
            name="Antigravity IDE",
            version="2.6.0",
        )
        registry.native_provider = type("Provider", (), {"source": "apt"})()
        with patch.object(registry, "load_sources", return_value=snapshot) as load:
            replacement = registry.find_native_replacement(info)
        load.assert_called_once_with({"apt"})
        self.assertIsNotNone(replacement)
        self.assertEqual(replacement.package_name, "antigravity")


class TestPackageInstallerDialog(unittest.TestCase):
    def test_dialog_creation(self):
        import gi

        gi.require_version("Gtk", "3.0")
        from gi.repository import Gtk

        if not Gtk.init_check()[0]:
            self.skipTest("GUI display (X11/Wayland) mevcut değil.")

        from sourcedock.ui.components.package_installer_dialog import PackageInstallerDialog

        info = LocalPackageInfo(
            file_path="/tmp/fake.deb",
            format="deb",
            name="Sample App",
            version="1.0.0",
            summary="A short summary",
            description="A detailed long description",
            size_bytes=1048576,
            architecture="amd64",
            maintainer="Test Dev <dev@test.org>",
            dependencies=["libc6", "python3"],
        )
        parent = Gtk.Window()
        dialog = PackageInstallerDialog(parent, info, language="tr")
        self.assertEqual(dialog.info.name, "Sample App")
        self.assertTrue(dialog.should_create_desktop)
        dialog.destroy()
        parent.destroy()


class TestFlatpakInstallScope(unittest.TestCase):
    def test_flatpak_scope_command_formation(self):
        from unittest.mock import MagicMock
        from sourcedock.backend.local_packages import install_local_flatpak

        mock_runner = MagicMock()
        mock_runner.command_exists.return_value = True

        # 1. Varsayılan --user scope testi
        install_local_flatpak(mock_runner, "/path/to/app.flatpak", scope="--user")
        mock_runner.run.assert_called_once()
        called_cmd = mock_runner.run.call_args[0][0]
        self.assertIn("--user", called_cmd)
        self.assertIn("/path/to/app.flatpak", called_cmd)
        self.assertNotIn("--system", called_cmd)

        mock_runner.reset_mock()

        # 2. --system scope testi
        install_local_flatpak(mock_runner, "/path/to/app.flatpak", scope="--system")
        mock_runner.run_privileged.assert_called_once()
        called_sys_cmd = mock_runner.run_privileged.call_args[0][0]
        self.assertIn("--system", called_sys_cmd)
        self.assertIn("/path/to/app.flatpak", called_sys_cmd)

        mock_runner.reset_mock()

        # 3. reinstall=True testi
        install_local_flatpak(mock_runner, "/path/to/app.flatpak", scope="--system", reinstall=True)
        called_reinst_cmd = mock_runner.run_privileged.call_args[0][0]
        self.assertIn("--reinstall", called_reinst_cmd)

    def test_flatpak_already_installed_graceful_recovery(self):
        from unittest.mock import MagicMock
        from sourcedock.backend.local_packages import install_local_flatpak
        from sourcedock.core.runner import BackendError

        mock_runner = MagicMock()
        mock_runner.command_exists.return_value = True
        mock_runner.run_privileged.side_effect = BackendError(
            "hata: ai.example.App'in bu sürümü zaten kurulu. already installed."
        )

        # Hata fırlatılmamalı, nazikçe karşılanıp başarı kabul edilmeli
        try:
            install_local_flatpak(mock_runner, "/path/to/app.flatpak", scope="--system")
        except BackendError:
            self.fail("install_local_flatpak 'already installed' hatasında istisna fırlatmamalı!")


class TestAppImageMove(unittest.TestCase):
    def test_appimage_is_moved(self):
        from sourcedock.backend.local_packages import install_local_appimage

        runner = CommandRunner()
        with tempfile.TemporaryDirectory() as tmp_downloads, tempfile.TemporaryDirectory() as tmp_apps:
            src = Path(tmp_downloads) / "TestApp-x86_64.AppImage"
            src.write_text("#!/bin/sh\necho test\n")

            dest = install_local_appimage(runner, str(src), target_dir=tmp_apps, create_desktop=False)
            self.assertTrue(os.path.exists(dest))
            self.assertFalse(src.exists(), "AppImage taşınmış olmalı ve kaynak indirme dosyasında kalmamalı!")


class TestPackageVersionComparison(unittest.TestCase):
    def test_compare_versions(self):
        from sourcedock.backend.local_packages import compare_versions

        self.assertEqual(compare_versions("0.6.1-1", "0.6.1-1"), 0)
        self.assertEqual(compare_versions("0.6.0", "0.6.1-1"), -1)
        self.assertEqual(compare_versions("0.7.0", "0.6.1-1"), 1)
        self.assertEqual(compare_versions("v1.2.0", "1.2.0"), 0)
        self.assertEqual(compare_versions("1.0.0", "1.0.1"), -1)

    def test_get_installed_package_status_deb(self):
        from unittest.mock import MagicMock
        from sourcedock.backend.local_packages import get_installed_package_status
        from sourcedock.core.models import LocalPackageInfo

        mock_runner = MagicMock()
        info = LocalPackageInfo(
            file_path="/tmp/test.deb",
            format="deb",
            name="gridcraft",
            version="0.6.2",
            extra_info={"package_name": "gridcraft"},
        )

        # 1. Daha eski sürüm kurulu -> upgradable
        mock_res = MagicMock()
        mock_res.stdout = "install ok installed###0.6.1-1"
        mock_runner.run.return_value = mock_res

        status = get_installed_package_status(mock_runner, info)
        self.assertTrue(status.is_installed)
        self.assertEqual(status.installed_version, "0.6.1-1")
        self.assertEqual(status.status, "upgradable")

        # 2. Aynı sürüm kurulu -> same_version
        info.version = "0.6.1-1"
        status = get_installed_package_status(mock_runner, info)
        self.assertTrue(status.is_installed)
        self.assertEqual(status.status, "same_version")

        # 3. Daha yeni sürüm kurulu -> downgrade
        info.version = "0.6.0"
        status = get_installed_package_status(mock_runner, info)
        self.assertTrue(status.is_installed)
        self.assertEqual(status.status, "downgrade")

        # 4. Kurulu değil -> not_installed
        mock_res.stdout = "unknown ok not-installed"
        status = get_installed_package_status(mock_runner, info)
        self.assertFalse(status.is_installed)
        self.assertEqual(status.status, "not_installed")


class TestLaunchLocalPackage(unittest.TestCase):
    def test_launch_flatpak(self):
        from unittest.mock import MagicMock
        from sourcedock.backend.local_packages import launch_local_package
        from sourcedock.core.models import LocalPackageInfo

        mock_runner = MagicMock()
        mock_runner.command_exists.return_value = True
        info = LocalPackageInfo(
            file_path="/tmp/test.flatpak",
            format="flatpak",
            name="SampleApp",
            extra_info={"app_id": "org.sample.App"},
        )
        ok = launch_local_package(mock_runner, info)
        self.assertTrue(ok)
        mock_runner.spawn.assert_called_with(["flatpak", "run", "org.sample.App"])

    def test_launch_appimage(self):
        from unittest.mock import MagicMock
        from sourcedock.backend.local_packages import launch_local_package
        from sourcedock.core.models import LocalPackageInfo

        with tempfile.NamedTemporaryFile(suffix=".AppImage", delete=False) as tf:
            tf.write(b"#!/bin/sh\n")
            appimage_path = tf.name
        os.chmod(appimage_path, 0o755)

        try:
            mock_runner = MagicMock()
            info = LocalPackageInfo(
                file_path=appimage_path,
                format="appimage",
                name="MyTool",
            )
            ok = launch_local_package(mock_runner, info)
            self.assertTrue(ok)
            mock_runner.spawn.assert_called_with([appimage_path])
        finally:
            os.remove(appimage_path)


if __name__ == "__main__":
    unittest.main()
