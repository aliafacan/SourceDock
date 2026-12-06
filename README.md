<div align="center">

[ **English** ](README.md) &nbsp;•&nbsp; [ **Türkçe** ](README.tr.md) &nbsp;•&nbsp; [ **Deutsch** ](README.de.md) &nbsp;•&nbsp; [ **Español** ](README.es.md) &nbsp;•&nbsp; [ **Português (BR)** ](README.pt_BR.md) &nbsp;•&nbsp; [ **Français** ](README.fr.md)

<br/>

<img src="assets/sourcedock_128.png" width="96" alt="SourceDock Logo" />

# SourceDock

**A native GTK 3 desktop application and package manager for Linux.**

[![SourceDock CI](https://github.com/aliafacan/SourceDock/actions/workflows/ci.yml/badge.svg)](https://github.com/aliafacan/SourceDock/actions)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)
[![Platform: Linux](https://img.shields.io/badge/Platform-Linux-lightgrey.svg)](docs/COMPATIBILITY.md)

</div>

---

SourceDock is a modern, modular, and distro-agnostic Linux desktop software management tool built with Python and GTK 3. It provides a unified interface for browsing, discovering, updating, and removing system packages, Flatpaks, Snaps, and local software packages without compromising desktop responsiveness or system security.

## What’s new in 2.1.0

- **Provider-backed bulk update tracking:** Each selected application remains visible with an explicit pending, running, completed, failed, or provider-group status.
- **Persistent installed columns:** User-resized widths survive language changes and restarts, with a reset action.
- **Trustworthy Snap dates and shortcut cleanup:** Local snapd change evidence drives dates, and stale user launchers are reviewed after removal.
- **Per-application details and retry:** Select a bulk-update row to inspect its provider events, open the complete log when needed, and retry only failed applications that still have an update after inventory refresh.

- **Multi-tabbed Settings & Per-Source Update Policy:** Configure independent update check schedules (*Never, On startup, Hourly, Daily, Weekly*) for Native (APT/DNF/Pacman/Zypper), Flatpak, and Snap, with instant auto-save and a toggle to pause/resume system-wide `snapd` background auto-updates.
- **Unified Disk & Cache Cleanup:** Inspect and clean APT download caches, unused `autoremove` packages, old disabled Snap revisions, and unused Flatpak runtimes with per-item selection and reclaimable size estimates.
- **Startup Applications (Autostart) Manager:** Dedicated User & System tabs to enable/disable, edit, test-launch, or add custom startup entries in UI, silent background, or Terminal mode.
- **Repository Scan & Modern Desktop UI:** Explicit **Scan Repositories** action and last-checked timestamp in Updates, consistent `HeaderBar` controls across independent dialogs, and modernized segmented-pill tabs across Light and Dark themes.

### Earlier in 2.0.0

- **Application permissions:** the Installed page now opens a themed, tabbed permission view with each application's icon. Flatpak permissions can be changed, including adding or removing specific folders; Snap connections can be switched. Native packages show their available security information.
- **Reliable permission switches:** a change appears only after it succeeds. Canceling the administrator password prompt or a failed command leaves the previous state visible. Successful Snap authorization is reused for up to 15 minutes.
- **Consistent desktop UI:** permission text follows the application scale, and window controls better match the other header buttons.
- **1.4.11 package improvements:** Pacman package discovery and selected updates, APT multiarch detection, Linux Mint's APT path, and window controls on KDE Plasma, Cinnamon and MATE were improved.
- **Earlier 1.4.10 improvements:** installed-list reconciliation, source switching, the separate System filter, concurrent provider operations and clearer progress remain available. See the [changelog](CHANGELOG.md) for details.

Build and install the current source with [build.sh](build.sh). It verifies the package checksum and uses APT to install or reinstall it; administrator access is requested only for installation.

```bash
./build.sh
```

## Screenshots

<div align="center">

### Software Discovery & Store (Light Mode)
![Discover & Store View](docs/screenshots/v2.0.0/discover-light.png)

### Installed Applications (Dark Mode)
![Installed Applications View](docs/screenshots/v2.0.0/installed-dark.png)

### Application Permissions (Dark Mode)
![Application Permissions](docs/screenshots/v2.0.0/permissions-dark.png)

### Disk & Cache Cleanup (Dark Mode)
![Disk & Cache Cleanup](docs/screenshots/v2.0.0/cleanup-dark.png)

### Startup Applications (Light Mode)
![Startup Applications](docs/screenshots/v2.0.0/autostart-light.png)

### Unified Updates Center (Dark Mode)
![Updates Center View](docs/screenshots/v2.0.0/updates-dark.png)

### Bulk Update Progress (Live and Failure States)
![Bulk update progress in light mode](docs/screenshots/v2.1.0/bulk-update-progress-success-light.png)
![Bulk update progress in dark mode](docs/screenshots/v2.1.0/bulk-update-progress-success-dark.png)
![Bulk update partial failure in light mode](docs/screenshots/v2.1.0/bulk-update-progress-failure-light.png)
![Bulk update partial failure in dark mode](docs/screenshots/v2.1.0/bulk-update-progress-failure-dark.png)

### Application source switching

![Application source switching](docs/screenshots/v1.4.10/source-switch-dark-en.png)

### Shared system components

![Shared system components](docs/screenshots/v1.4.10/system-dark-en.png)

Captured from SourceDock 1.4.10 with read-only host metadata; no package operations were executed for these screenshots.

<br/>

**Additional Screens:**
[Application Details](docs/screenshots/v1.4.10/details-light-en-100-1366x768.png) &bull;
[Standalone Package Installer](docs/screenshots/v1.4.10/installer-dark-en-100-1366x768.png) &bull;
[Settings & Preferences](docs/screenshots/v2.0.0/settings-update-policy-dark.png) &bull;
[Help & User Guide](docs/screenshots/v2.0.0/help-light.png) &bull;
[Operations Log](docs/screenshots/v2.0.0/operations-dark.png) &bull;
[Packages View](docs/screenshots/v2.0.0/packages-dark.png)

</div>

---

## Core Features

- **Unified Application Management**: Browse, search, inspect, and remove software across system packages and desktop applications with responsive sidebar navigation.
- **Clear workspace views**: Discover, Installed, Updates, Operations, System Packages, Install Package, Settings, and Help; Updates separates Applications, System, Runtimes, and Firmware.
- **Provider-aware architecture**: APT is the primary native integration; DNF, Pacman, and Zypper backends are experimental. Flatpak, Snap, AppImage, portable archives, and fwupd are optional and depend on host tools.
- **Standalone Package Installer**: Preview `.deb` packages before installation, checking description, architecture, file size, dependencies, and origin.
- **Application Permissions**: Review Flatpak, Snap and native package security information; manage Flatpak folder access and available Snap connections.
- **Safe Transaction Execution**: Non-blocking asynchronous command runner with provider-scoped transaction queues, bounded read-only queries, and sensitive credential masking.
- **Transparent Operation History**: Bounded, inspectable transaction logs with user-controlled export and clearing.
- **Desktop Personalization**: Full Dark, Light, and System theme modes, 90%–125% user interface scaling, and six-language localization (TR/EN/DE/ES/PT-BR/FR).

---

## Installation

SourceDock is distributed as a standard Debian package (`.deb`) for Debian-based distributions (Zorin OS, Ubuntu, Debian, Linux Mint, etc.).

1. Download the matching `.deb` package and SHA-256 checksum from the [SourceDock 2.1.0 release](https://github.com/aliafacan/SourceDock/releases/tag/v2.1.0).
2. Verify the package checksum:
   ```bash
   sha256sum -c sourcedock_2.1.0_all.deb.sha256
   ```
3. Install the package via APT:
   ```bash
   sudo apt install ./sourcedock_2.1.0_all.deb
   ```
4. Launch SourceDock:
   ```bash
   sourcedock
   ```

*(Note: The `voltapp` command remains available as a backward-compatibility alias.)*

### Uninstallation

To remove SourceDock while keeping user settings:
```bash
sudo apt remove sourcedock
```

To remove SourceDock, its system package configuration, and local cache:
```bash
sudo apt purge sourcedock
rm -rf ~/.cache/sourcedock ~/.config/sourcedock
sudo apt autoremove
```

If the legacy package is installed, remove it separately:
```bash
sudo apt purge voltapp
```*

### GNOME Shell Desktop Integration (Optional)

The `.deb` package installs the GNOME desktop right-click integration (`sourcedock-menu@aliafacan.dev`) to `/usr/share/gnome-shell/extensions/`. GNOME Shell requires new extensions to be enabled explicitly by the user:

1. Enable the extension:
   ```bash
   gnome-extensions enable sourcedock-menu@aliafacan.dev
   ```
2. Verify its status:
   ```bash
   gnome-extensions info sourcedock-menu@aliafacan.dev
   ```

*(Note: If the extension is not immediately recognized by GNOME Shell after installation, log out and log back in to refresh your desktop session).*

---

## Compatibility & Support Matrix

| Environment | Status | Verification Evidence |
| :--- | :---: | :--- |
| **Zorin OS 18.1** | **Verified** | Real workstation testing: clean `.deb` installation, live desktop navigation, and actual APT package install/remove cycles. |
| **Zorin OS 17.x** | **Untested** | Core stack compatible with Ubuntu 22.04 base; covered by automated CI test suite. |
| **Ubuntu 22.04 & 24.04** | **CI target** | The repository CI workflow runs the guarded unittest suite under Xvfb/Openbox, Ruff, compileall, and `.deb` build checks. A current remote CI result is not claimed here. |
| **Debian 12** | **Compatible** | Compatible dependencies via `.deb` package (Python 3.11+ and GTK 3); live hardware testing pending. |
| **Debian 11** | **Unsupported** | Ships with Python 3.9 by default; SourceDock strictly requires Python >= 3.10. |
| **Fedora / openSUSE / Arch** | **Experimental** | DNF, Zypper, and Pacman integrations are present but require real-host validation; native packaging (.rpm / PKGBUILD) is not provided. |

For detailed environment test breakdowns and architectural boundaries, see [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md).

---

## Limitations & Security

- **Do Not Run as Root**: SourceDock should always be launched from a regular user desktop session. Privileged package operations (APT/system actions) request authorization using `sudo` with secure in-memory caching and a strict 15-minute TTL.
- **Optional Tools**: Flatpak, Snap, and fwupd integrations are strictly optional. If not installed on the host, their sections remain inactive without error.
- **Hardware Firmware**: Firmware devices are inspected in read-only mode via `fwupd`; automated hardware flashing is never initiated.
- **GNOME Shell Extension**: The optional right-click extension (`sourcedock-menu@aliafacan.dev`) targets modern GNOME Shell (46+) AppMenu APIs.

---

## For Developers

### Prerequisites
- Python 3.10+
- PyGObject & GTK 3: `python3-gi`, `python3-gi-cairo`, `gir1.2-gtk-3.0`, `gir1.2-gdkpixbuf-2.0`
- Testing & Build: `xvfb`, `openbox`, `dpkg-dev`, `desktop-file-utils`

### Running from Source
```bash
# Run application directly from repository root
python3 main.py

# Inspect a local .deb package in standalone mini-installer mode
python3 main.py /path/to/package.deb
```

### Running the Test Suite
The guarded unittest suite runs headless under an Xvfb display and Openbox window manager. The repository is the source of truth for the current test count:
```bash
xvfb-run -a bash -c 'openbox >/dev/null 2>&1 & wm=$!; trap "kill $wm 2>/dev/null || true" EXIT; /usr/bin/python3 tools/run_tests.py --require-wm'
```

### Building the Debian Package
```bash
bash packaging/build_deb.sh dist
```

---

## Project Documentation

- [Contributing Guide](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [System Architecture](docs/ARCHITECTURE.md)
- [Compatibility Matrix](docs/COMPATIBILITY.md)
- [Changelog](CHANGELOG.md)
- [Security Policy](SECURITY.md)
- [License (GPL-3.0)](LICENSE)
