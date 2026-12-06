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
DEMO_STATE = os.environ.get("SOURCEDOCK_DEMO_STATE", "success")
OUTPUT = ROOT / "docs" / "screenshots" / "v2.1.0" / f"bulk-update-progress-{DEMO_STATE}-{DEMO_THEME}.png"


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
    apps.extend([
        UnifiedApplication("apt:inkscape", "Inkscape", SOURCE_APT, "1.4.1", package_name="inkscape", update_note="1.4.2"),
        UnifiedApplication("apt:audacity", "Audacity", SOURCE_APT, "3.6.4", package_name="audacity", update_note="3.7.0"),
        UnifiedApplication("snap:deckcraft", "DeckCraft", SOURCE_SNAP, "0.20.0", package_name="deckcraft", update_note="0.20.1"),
        UnifiedApplication("apt:libreoffice", "LibreOffice", SOURCE_APT, "25.2.3", package_name="libreoffice", update_note="25.2.4"),
    ])
    # The two documented states mirror the real synthetic demo flow: a live
    # run with no errors and a completed run with one actionable failure.
    if DEMO_STATE not in {"success", "failure"}:
        raise SystemExit("SOURCEDOCK_DEMO_STATE must be success or failure")
    window = OperationProgressWindow(
        "Toplu güncelleme",
        f"{len(apps)} uygulama güncelleniyor",
        parent,
        language="tr",
        tracked_applications=apps,
    )
    # Keep the dialog large enough to show the fixed summary, a useful slice
    # of the scrollable list, details, and actions without growing with all 20
    # rows.  This mirrors the production window at a narrow desktop size.
    window.set_default_size(640, 820)
    window.resize(640, 820)
    if DEMO_STATE == "success":
        for source, package in (
            ("apt", "firefox"), ("flatpak", "org.gnome.Builder"), ("snap", "spotify"),
            ("apt", "vlc"), ("flatpak", "org.gimp.GIMP"), ("snap", "wordcraft"),
            ("apt", "code"), ("flatpak", "org.kde.krita"), ("apt", "inkscape"),
        ):
            window.append_log(f"SOURCEDOCK_PACKAGE done {source} {package}")
        window.append_log("SOURCEDOCK_PACKAGE running apt audacity")
    else:
        for source, package in (
            ("apt", "firefox"), ("flatpak", "org.gnome.Builder"), ("snap", "spotify"),
            ("apt", "vlc"), ("flatpak", "org.gimp.GIMP"), ("snap", "wordcraft"),
            ("apt", "code"), ("flatpak", "org.kde.krita"), ("apt", "inkscape"),
            ("apt", "audacity"), ("apt", "libreoffice"),
        ):
            window.append_log(f"SOURCEDOCK_PACKAGE done {source} {package}")
        window.append_log("SOURCEDOCK_PACKAGE failed snap deckcraft")
        window.append_log("Örnek hata: DeckCraft için kaynak yanıt vermedi.")
        window.finish(False, "Örnek hata: DeckCraft için kaynak yanıt vermedi.")
    window.append_log("SOURCEDOCK_PHASE running apt")
    window.show_all()
    settle(500)
    adjustment = window._tracked_list.get_parent().get_vadjustment()
    print(
        f"{len(apps)} rows: window=640x820, scroll_upper={adjustment.get_upper():.0f}, "
        f"page_size={adjustment.get_page_size():.0f}"
    )
    # Capture the real GTK window surface.  OffscreenWindow does not apply
    # the window's theme background consistently and produced black bands in
    # the release screenshots.
    gdk_window = window.get_window()
    if gdk_window is None:
        raise SystemExit("Could not access progress window surface")
    width = window.get_allocated_width()
    height = window.get_allocated_height()
    pixbuf = Gdk.pixbuf_get_from_window(gdk_window, 0, 0, width, height)
    if pixbuf is None:
        raise SystemExit("Could not capture progress window")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    pixbuf.savev(str(OUTPUT), "png", [], [])
    print(OUTPUT)
    window.destroy()
    parent.destroy()


if __name__ == "__main__":
    main()
