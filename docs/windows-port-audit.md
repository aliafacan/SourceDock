# Windows port audit — 2026-12-06

## Baseline and preservation

Read-only reference: `f5497ed0de0e7fed397cbbb85cdd55d4fb80fc65` (current HEAD).
This is a source reference, not a claim of a tested Linux installation. Existing
`docs/screenshots/v2.0.0` and the theme/language screenshots are visual references.
No branch switch, reset, clean, deletion or commit was performed.

Pre-existing tracked changes: `.github/pull_request_template.md`,
`sourcedock/backend/local_packages.py`, `sourcedock/backend/manager.py`,
`sourcedock/backend/portable.py`, `tests/test_stage4.py`. These include portable
launcher repairs and must be preserved. `win/` is untracked and contains prior
prototypes. Source UI and theme have no initial tracked diff. An initial Git
status reported a short read of the PR template; subsequent reads succeeded.

## Inventory

| Area | Existing implementation and Windows implications |
| --- | --- |
| Languages | Python production application; shell/PowerShell packaging; C# and Tk Windows experiments |
| Framework | PyGObject, GTK 3.0, Gdk 3.0, GdkPixbuf 2.0, Gio/GLib/Pango; no framework replacement required |
| Entry | `main.py`: main window, details, uninstall, local installer, inventory export/restore |
| Window/navigation | `ui/window.py` composes view mixins; `shell_view.py` sidebar/header and hidden-tab notebook |
| Pages | installed, store/discovery/search, packages, updates, operations, settings, help; advanced dialogs |
| Components | details, permissions, autostart, cleanup, installer, removal, progress, toast, view states |
| Appearance | `theme.py` shared CSS tokens, light/dark/system, reduced motion, scale; `assets/` PNG/SVG app icons |
| Models | `core/models.py`: UnifiedApplication, StoreResult, PackageInfo, ApplicationSnapshot, local package/status |
| Backend | ApplicationRegistry and BaseNativeProvider; APT/DNF/Pacman/Zypper, Flatpak, Snap, firmware, portable/AppImage |
| Store | StoreRegistry concurrent provider queries, generation-aware UI results, search cache and AppStream metadata |
| Operations | core runner/process/transactions: callbacks, deadlines, cancellation policy, serialized resources |
| UI workers | existing threading plus GLib.idle_add; reuse instead of a second event/operation framework |
| Logs/history | bounded/redacted OperationHistory; progress component and Operations view |
| Updates | backend/updates.py catalog, registry update operations, scheduled UI checks; release updater is Linux-specific |
| Sources | backend/sources.py currently Linux repos/Flatpak; requires WinGet source service |
| Preferences | preferences.py dataclass/JSON, currently ~/.config; common settings and six locale catalogs retained |
| Cache | inventory cache/fingerprint, store search/metadata, icon cache; Linux paths need platform routing |
| Localization | i18n.py and locales/{en,tr,de,es,fr,pt_BR}.json; use existing fallback mechanism |
| Desktop | notifications use Linux command; .desktop/autostart/GNOME extension are platform-specific; no tray implementation found in inspected Python sources |
| Tests | unittest with `tools/run_tests.py` host-mutation guard; GTK tests need native runtime/display |
| Linux distribution | run/build shell scripts, Debian packaging, desktop metadata and Polkit helper retained |

## Prior port failures

* Tk and WinForms recreated the interface instead of reusing the GTK widgets/CSS.
  They are not the release architecture; retain files as pre-existing work.
* WinForms WingetService adds `--output json` to list/search/upgrade. Installed
  WinGet v1.29.380 `list --help` does not expose that option. Do not assume JSON
  support. Prior UI displayed HRESULT without useful stdout diagnostics.
* Python table parser recognizes only English Name/Id and can silently return
  an empty list for unsupported output. Identity/source and metadata need review.
* Existing commands automatically accept agreements; this conflicts with the
  requested consent policy and must not carry into the production service.
* GTK windows_entry runs Linux main.py; windows_adapter monkeypatches os.geteuid.
  It neither selects a Windows registry nor isolates Linux services.
* Existing runtime setup performs a partial MSYS2 update (`pacman -Sy`) and uses
  shell interpolation; replace with explicit native launch and checked setup.
* Previous claims that normal winget list success proves the specific error's
  cause were too strong. Exact failing arguments/error evidence is required.

## Minimum architecture decision

Keep original GTK layouts, components, theme, models and operation UI. Add lazy
platform factories for application/store services, Windows paths and capabilities.
Do not alias Windows as APT, monkeypatch os or copy UI files. Linux factories must
continue to select existing registries. Windows-only imports remain lazy.
Windows source labels/actions are capabilities, not a new page design.

Use native UCRT64 GTK3/Python/PyGObject built together; MSYS2 is a developer tool,
not a Linux runtime requirement for the shipped application. Runtime bundling is
required for end users. Current selected Python 3.10.20 has neither gi nor pytest;
`C:/msys64/ucrt64/bin/python.exe` is absent. No dependency was installed.

## WinGet integration decision gates

COM offers structured package objects and operation progress but needs a supported
Python interop/distribution story. Microsoft.WinGet.Client exposes structured
PowerShell objects and is preferred over locale-sensitive table parsing where
available. CLI needs an isolated adapter, command capability checks, source+ID
identity, signed HRESULT normalization, and explicit agreement handling. Only one
primary provider plus a justified fallback should be implemented. Do not install
the PowerShell module or repair App Installer without consent.

Official references checked: [GTK Windows](https://www.gtk.org/docs/installations/windows/),
[PyGObject](https://pygobject.gnome.org/getting_started.html),
[WinGet](https://learn.microsoft.com/windows/package-manager/winget/),
[WinGet source](https://github.com/microsoft/winget-cli).
GTK documentation explicitly supports UCRT64 gtk3 and python-gobject packages.

## Verification gates and remaining work

Audit precedes implementation. Next: lazy platform selection and Windows services,
read-only real queries, consent-aware operation commands, original UI binding,
visual parity, guarded unit tests, then packaging. Runtime setup and real package
transactions require explicit consent. Never use install/uninstall as smoke tests.

Native GTK startup, screenshot parity, DPI 100/125/150/200, multi-monitor,
Windows 10/11 matrix, UAC, installer cancellation, offline behavior and clean-machine
packaging are NOT verified. Linux runtime is unavailable; preserve Linux code and
run portable tests, then document external regression checks. Package artifacts
must not be called release-ready before these gates pass.
