#!/usr/bin/env python3
"""Capture a deterministic bulk-update progress window for release review."""

from __future__ import annotations

from pathlib import Path
import os
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import gi

gi.require_version("Gdk", "3.0")
gi.require_version("Gtk", "3.0")
from gi.repository import Gdk, Gtk

from sourcedock.core.models import SOURCE_APT, SOURCE_FLATPAK, SOURCE_SNAP, UnifiedApplication
from sourcedock.theme import get_theme_css
from sourcedock.ui.components.progress import OperationProgressWindow


ROOT = Path(__file__).resolve().parents[1]
DEMO_THEME = os.environ.get("SOURCEDOCK_DEMO_THEME", "dark")
OUTPUT = ROOT / "docs" / "screenshots" / "v2.1.0" / f"bulk-update-progress-20-demo-{DEMO_THEME}.png"


def settle(milliseconds: int = 250) -> None:
    deadline = time.monotonic() + milliseconds / 1000
    while time.monotonic() < deadline:
        while Gtk.events_pending():
            Gtk.main_iteration_do(False)
        time.sleep(0.01)


def main() -> None:
    if not Gtk.init_check()[0]:
        raise SystemExit("GTK display is required")
    settings = Gtk.Settings.get_default()
    if settings is not None:
        settings.set_property("gtk-application-prefer-dark-theme", DEMO_THEME == "dark")
    screen = Gdk.Screen.get_default()
    if screen is not None:
        css = Gtk.CssProvider()
        css.load_from_data(get_theme_css(DEMO_THEME, "100").encode("utf-8"))
        Gtk.StyleContext.add_provider_for_screen(
            screen, css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

    parent = Gtk.Window()
    parent.set_default_size(1, 1)
    apps = [
        UnifiedApplication("apt:firefox", "Firefox", SOURCE_APT, "146.0", package_name="firefox", update_note="147.0"),
        UnifiedApplication("flatpak:org.gnome.Builder", "GNOME Builder", SOURCE_FLATPAK, "48.2", package_name="org.gnome.Builder", update_note="48.3"),
        UnifiedApplication("snap:spotify", "Spotify", SOURCE_SNAP, "1.2.95", package_name="spotify", update_note="1.2.96"),
        UnifiedApplication("apt:vlc", "VLC Media Player", SOURCE_APT, "3.0.21", package_name="vlc", update_note="3.0.22"),
        UnifiedApplication("flatpak:org.gimp.GIMP", "GIMP", SOURCE_FLATPAK, "3.0.2", package_name="org.gimp.GIMP", update_note="3.0.3"),
        UnifiedApplication("snap:wordcraft", "WordCraft", SOURCE_SNAP, "0.20.1", package_name="wordcraft", update_note="0.20.2"),
        UnifiedApplication("apt:code", "Visual Studio Code", SOURCE_APT, "1.96", package_name="code", update_note="1.97"),
        UnifiedApplication("flatpak:org.kde.krita", "Krita", SOURCE_FLATPAK, "5.2.6", package_name="org.kde.krita", update_note="5.2.7"),
    ]
    for index in range(12, 24):
        apps.append(
            UnifiedApplication(
                f"apt:demo-{index}",
                f"Demo Uygulaması {index}",
                SOURCE_APT,
                f"{index}.4.0",
                package_name=f"demo-{index}",
                update_note=f"{index}.4.1",
            )
        )
    window = OperationProgressWindow(
        "Toplu güncelleme",
        "20 uygulama güncelleniyor",
        parent,
        language="tr",
        tracked_applications=apps,
    )
    window.set_default_size(720, 620)
    window.resize(720, 620)
    window.append_log("SOURCEDOCK_PACKAGE done apt firefox")
    window.append_log("SOURCEDOCK_PACKAGE done flatpak org.gnome.Builder")
    window.append_log("SOURCEDOCK_PACKAGE done snap spotify")
    window.append_log("SOURCEDOCK_PACKAGE done apt vlc")
    window.append_log("SOURCEDOCK_PACKAGE running flatpak org.gimp.GIMP")
    window.append_log("SOURCEDOCK_PACKAGE failed snap wordcraft")
    window.append_log("SOURCEDOCK_PHASE running apt")
    window.show_all()
    child = window.get_child()
    window.remove(child)
    window.destroy()
    tracked_scroll = window._tracked_list.get_parent().get_parent()
    tracked_scroll.set_max_content_height(280)
    tracked_scroll.set_min_content_height(150)
    offscreen = Gtk.OffscreenWindow()
    offscreen.set_default_size(720, 620)
    offscreen.set_size_request(720, 620)
    offscreen.add(child)
    offscreen.show_all()
    settle(500)
    adjustment = tracked_scroll.get_vadjustment()
    print(
        f"20 rows: window=720x620, scroll_upper={adjustment.get_upper():.0f}, "
        f"page_size={adjustment.get_page_size():.0f}"
    )
    pixbuf = offscreen.get_pixbuf()
    if pixbuf is None:
        raise SystemExit("Could not capture progress window")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    pixbuf.savev(str(OUTPUT), "png", [], [])
    print(OUTPUT)
    offscreen.destroy()
    parent.destroy()


if __name__ == "__main__":
    main()
