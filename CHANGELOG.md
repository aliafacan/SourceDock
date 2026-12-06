# Changelog

## 2.1.0 - 2026-12-06

### Updates and inventory

- Added application-level live rows to bulk update progress, preserving explicit provider/group evidence for APT transactions and package events for Flatpak and Snap.
- Added per-application and complete operation details, plus inventory-aware retry for failed updates that remain available.
- Persisted installed-table column widths by stable, language-independent column IDs with a reset action.
- Read Snap installation and refresh dates from the local snapd change journal; unknown dates remain unknown instead of being inferred from filesystem timestamps.
- Offered a review dialog for invalid user-level menu shortcuts after successful removal, moving only explicitly selected entries to Trash.

## 2.0.1 - 2026-12-01

- Match portable archives to the bundled desktop entry for their executable and prefer the declared launcher icon.
- Detect window identities for packaged Electron and Gecko applications, including Antigravity and Zotero.
- Repair launcher identities and missing icons for existing SourceDock-managed portable installations when package metadata is available.
- Fill missing APT installation dates from installer package records, preserving recorded update and reinstall dates.
- Clarify that the Snap auto-refresh hold applies to background updates and manual refreshes remain available.

## 2.0.0 - 2026-11-26

### Update policy, system maintenance, autostart & windowing

- Reorganize Settings into three clean tabs (*General & Appearance*, *Update Policy*, *System & Sources*) and disable accidental mouse-wheel changes on dropdowns.
- Add per-source update check schedules (Never, On startup, Hourly, Daily, Weekly) for Native (APT/DNF/Pacman/Zypper), Flatpak, and Snap, plus a system-level toggle to pause or resume `snapd` background auto-updates (`snap refresh --hold=forever` / `--unhold`).
- Add a unified **Disk & Cache Cleanup** dialog (`APT` download cache and `autoremove`, old disabled `Snap` revisions, and unused `Flatpak` runtimes) showing reclaimable disk space before cleaning.
- Add XDG **Autostart** management (`~/.config/autostart`) directly in Application Details.
- Add a **Scan Repositories** action and last-checked timestamp to the Updates view, plus Export / Restore / Cleanup shortcuts in Settings.
- Apply consistent `Gtk.HeaderBar` titlebar controls and independent window movement across all secondary dialogs.

## 1.4.12 - 2026-11-22

### Application permissions

- Add an application permissions button to Installed Applications and organize Flatpak, Snap and native package information into readable tabs with application icons and theme-aware sizing.
- Let users add and remove individual Flatpak folder grants. Show the available Snap interfaces and explain the limits of Snap and native package isolation instead of offering unsupported folder controls.
- Prompt for administrator authorization when changing Snap connections and reuse the existing 15-minute password cache after a successful action.
- Update permission switches only after the backend succeeds; canceling authentication or a failed command preserves the previous visual state.
- Improve permission dialog typography, titlebar controls, and translations in all six languages.

## 1.4.11 - 2026-11-18

### Distribution support and package operations

- Improve Pacman package ownership lookups, localized installation dates, update discovery, sequential selected-package updates and dependency-conflict fallback.
- Fix APT update discovery for multiarch packages and prefer the system APT executable on Linux Mint.
- Improve desktop window controls on KDE Plasma, Cinnamon and MATE, and make operation details easier to open and read.
- Add cross-distribution VM test tooling and strengthen command-guarded test execution.

## 1.4.10 - 2026-11-04

### Updates, search and operation details

- Validate exact APT package names before privileged batch updates and separate operands from command options.
- Preserve user and system Flatpak installations when deduplicating selected updates.
- Refilter existing store results immediately after changing technical-package visibility, with clarified labels in all six languages.
- Add regression coverage for preference persistence, operation-detail windows, exact technical searches and mixed update sources.
- Refuse manual installation with incomplete sources, missing system Python/GTK dependencies or symbolic-link destinations before replacing installed files.
- Keep file-chooser sidebar selections readable in both themes.
- Remove confirmed uninstalls from the current lists without a full reload or update scan; retain failures and other Flatpak scopes.
- Prefer Electron product launcher artwork, use stable absolute icon paths and match its actual X11 window class for portable applications.
- Reconcile installed metadata quietly after installation and updates for every provider, retaining current filters and unrelated update selections without triggering update discovery.
- Keep internal sudo checks out of transaction logs, and report authorization, active package-manager phases, measured percentages and elapsed time for silent operations.
- Preserve portable desktop identity when launching through GIO and keep suggested-action text readable on the accent background.

- List installed Flatpak runtimes and Snap bases independently of update discovery, with a dedicated System filter and explicit typed removal warnings.
- Keep installed filters usable during operations; allow different package managers to mutate concurrently while serializing a shared database, including lingering processes.
- Reconcile only touched providers and retain unrelated inventories and update selections.
- Delay archive inspection dialogs to avoid flashing during fast previews, release modal installation previews during work and show one Flatpak percentage bar.
- Match Electron window classes to managed desktop IDs and repair existing owned launchers before launch.

### Search during package operations

- Give remote Snap searches a 15-second budget while continuing to publish faster provider results independently.
- Keep command-level timeouts in provider diagnostics and show localized retry messages instead of raw commands or subprocess errors.
- Keep useful partial results visible on a late provider failure, capture source diagnostics with each queued UI callback, and isolate errors between overlapping searches.
- Starting a store search no longer invalidates background post-operation inventory reconciliation.

### Application source switching

- Show an application's installed source on store cards and details, even when browsing another provider.
- Share conservative package/AppStream/desktop identities across native, Flatpak and Snap results; keep Chrome, Chromium and Chrome Beta distinct.
- Offer separate install-alongside and source-switch actions with an explicit choice of the old installation to remove.
- Verify the destination after installation and again under a mutation lock before removing only the selected old package without purge.
- Preserve the source-switch plan across authorization/classic retries; cancellation or failed verification never triggers old-package removal.
- Explain that profiles and sessions are not transferred automatically, with labels in all six languages.

### Portable replacement

- Detect a matching native application when inspecting a portable archive or AppImage.
- Offer an explicit opt-in flow that installs the portable version first and removes the matching APT installation only after success.
- Keep the existing native installation untouched when the replacement option is not selected or portable installation fails.
- Add localized replacement labels and regression coverage.
- Make archive inspection readable, report extraction and integration phases, and improve portable desktop taskbar identity.
- Prefer application icons over screenshots and keep portable version metadata separate from update status.
- Move the optional source archive to the desktop Trash after successful installation instead of permanently deleting it.
- Keep the archive in place when Trash integration is unavailable or fails.
- Batch selected native updates by provider so multiple APT packages use one privileged transaction and duplicate selections are ignored.
- Keep exact technical APT package searches such as `wireshark-doc` available while preserving the default application-focused store view.
- Add a persistent preference to open operation logs by default for installation, update and removal workflows.

## 1.4.9 - 2026-11-03

### APT update reliability

- Made the installed dpkg inventory plus `apt list --upgradable` the authoritative APT update source, including kernel, library, command-line, multiarch and third-party repository packages without requiring a `.desktop` launcher.
- Validate APT/dpkg exit status and structured package rows, retain architecture-qualified identities, and report timeouts, command failures or malformed output as an incomplete update check instead of “up to date”.
- Increased the read-only APT query timeout from 10 to 45 seconds, invalidated the installed-application cache on manual update refresh, and kept repository metadata refresh (`apt update`) separate and privilege-free unless explicitly requested.

### Store search

- Added an exact Debian package-name lookup through the configured APT candidate database when broad `apt-cache search` misses a package such as Notepadqq.
- Only show APT search entries with a real candidate, keep exact matches first, and preserve provider failure, timeout, partial-result and cached-result states instead of treating them as genuine zero results.

### Installation dates

- Parse current, rotated and compressed dpkg history chronologically with architecture-aware install, upgrade, remove and purge handling.
- Preserve the verified installation date across upgrades and establish a new date only after a verified reinstall.
- Removed dpkg `.list` and `.desktop` modification-time fallbacks; unavailable installation history is now shown as a localized unknown value rather than an invented update date.
- Versioned the installed-application cache so dates inferred by older releases are not reused.

### Installed applications UI

- Made bulk-removal confirmation dialogs screen-bounded with a scrollable selected-application list, preventing large selections from extending beyond the screen.
- Invalidate persisted installed-application inventories when refreshing or installing a new application version, so stale Flatpak/Snap-only snapshots cannot hide the APT provider.
- The final Debian package is published as `1.4.9` after removing intermediate hotfix revision assets from the release.
- APT installation and last-update dates are now loaded during the initial installed-applications scan, not only during update checks.

### Tests

- Added v1.4.9 regressions for six/zero APT updates, failures and timeouts, multiarch, kernel/library/CLI/third-party packages, held/phased annotations, stale inventories, exact/fallback/unavailable searches, provider partial failures and dpkg installation lifecycles.

## 1.4.8 - 2026-11-02

### Stability and safe package operations

- Fixed repeated administrator-password prompts after completed APT removals and stopped generic package errors from being classified as authentication failures.
- Preserved installed-application list anchors, selections, sorting and filters across table and card refreshes.
- Made the Store search field directly usable, with guarded local/global synchronization, Enter/button submission and stale-result protection.
- Reworked package progress reporting to separate download percentages from installation/configuration phases and use indeterminate progress when no reliable percentage exists.
- Added explicit operation states and capability-based cancellation. Critical package mutations now accept a cancellation request without terminating APT/dpkg processes.
- Added verified APT transaction snapshots and read-only rollback previews. Rollback execution remains intentionally disabled until a provider-safe, user-confirmed implementation is available.
- Documented the current sudo-only authorization boundary and the unshipped Polkit helper proof of concept.
- Corrected APT application metadata so dpkg upgrade history takes precedence over `.list` file mtimes when showing the last update date.
- Fixed local `.deb` installation on systems where the sudo timestamp cache is unavailable between validation and the package command by forwarding the entered password only through the protected sudo stdin channel.

## 1.4.7 - 2026-10-30

### Debian 13 & MATE Compatibility and Store Reliability

- Resolved GTK Store category button reentrancy and signal bounce that caused `RecursionError: maximum recursion depth exceeded` when switching categories or modifying search queries.
- Added reentrancy guards to category selection chips (`_updating_category_buttons`) and source filter toggles (`_updating_store_filters`) to safely prevent programmatic `set_active` state changes from triggering recursive `clicked`/`toggled` signal loops.
- Prevented redundant background search worker threads when rapidly clicking or re-selecting active category filters.
- Enforced generation tracking to discard stale search results from superseded worker threads.

### APT Authorization & Sudo Privilege Handling

- Improved privilege error classification: explicitly detected "not in the sudoers file" across locales and surfaced a clear, actionable guidance message explaining how to add the user to the `sudo` group (e.g., via root `usermod -aG sudo <user>`) without entering an infinite password retry loop.
- Added multilingual detection for sudo authentication failures across English, Turkish, German, French, and Spanish, safely distinguishing authentication failures from missing group permissions.
- Added a helpful username hint in administrator password dialogs to clarify that the current user's login password (sudo) is required, preventing confusion on Debian systems where root and user passwords differ.
- Handled missing `sudo` command gracefully with clear installation advice.
- Fixed locale leakage in `detect_system_language` when an explicit environment dictionary is provided.

### Regression Coverage & Test Scope

- Added automated regression suite `tests/test_debian_mate_compat.py` covering single-click, sequential clicks, active category re-selection, filter switching, rapid search submission, stale generation discarding, multilingual sudo error classification, sudoers permission separation, and secret redaction.
- Note on testing scope: Verified under automated test harness and Python 3.12/3.13; full end-to-end testing on bare-metal Debian 13/MATE awaits community feedback on Issue #6.


## 1.4.6 - 2026-10-23

### Installation Progress Clarity

- Keep transient `sudo` authentication diagnostics in the expandable details log without presenting them as a live installation failure.
- Preserve the real final command result so genuine authentication failures still open the password retry flow.

## 1.4.5 - 2026-10-23

### Snap Installation Reliability

- Wait for an active Snap transaction when snapd reports `change in progress` instead of showing a false installation failure.
- Detect whether the requested Snap was installed while the other transaction was running, then retry once when necessary.
- Show a live waiting message during the Snap transaction handoff and add regression coverage for the conflict path.

## 1.4.4 - 2026-10-23

### Reliability & Self-Update

- Reopen SourceDock automatically with the newly installed build after a successful self-update.
- Make toast close buttons dismiss the active notification reliably.
- Ignore malformed third-party `.desktop` files so one broken launcher cannot hide the rest of the installed applications.
- Added regression coverage for FreeOffice-style desktop entries and self-update behavior.

## 1.4.3 - 2026-10-23

### Updates & Notifications

- Added an explicit “Show all updates” action after filtering by an update summary card.
- Improved update group headers, spacing and group-level selection states.
- Aligned the sidebar release-check control with the displayed application version.
- Fixed transient notifications so the close button removes the active toast immediately and cancels its timeout.

## 1.4.2 - 2026-10-23

### Localization Quality

- Reviewed the German, Spanish, Brazilian Portuguese and French catalogues and removed the identified mixed-language strings from the application, installer, store and operations flows.
- Added a translation audit for catalogue parity, placeholders, Pango-style markup, duplicate JSON keys, untranslated candidates and security-sensitive messages.

### Translation Consistency

- Corrected terminology for installation, removal, updates, package sources, permissions, diagnostics and self-update notifications.
- Refreshed localized GTK screenshots for all six languages and the dark, light and system themes.

### Security Message Review

- Reviewed AppImage, Flatpak, Snap Classic, repository signature, administrator permission and destructive-operation warnings without weakening their meaning.

### UI Localization Fixes

- Fixed the known mixed-language AppImage error messages and localized status text used by the installed-applications and store views.

### Self-Update Verification

- Preserved the v1.4.1 verified DEB download, SHA-256 validation, normal authorization preview and restart-required flow for the v1.4.2 upgrade path.

## 1.4.1 - 2026-10-23

### UI & Provider Reliability
- Treat the visible header search field as the Store search source of truth while keeping the hidden page-local field as an internal mirror.
- Update UI workflow coverage for page-scoped search restoration and Enter-submitted Store searches.
- Verify provider failures through the new per-source status summary and unavailable source labels without duplicating raw timeout errors.

### Documentation & Verification
- Add a periodic, non-blocking GitHub Releases check with a localized update notification.
- Let the notification download and checksum-verify the matching DEB before opening the existing package preview and authorization flow.
- Use the latest current APT installation date after a package is removed and installed again.
- Update the Ubuntu 22.04/24.04 CI evidence to the current 295-test suite.
- Align installation instructions and package references with the 1.4.1 GitHub release assets.

## 1.4.0 - 2026-10-23

### Localization
- Add German, Spanish, Brazilian Portuguese and French catalogues alongside Turkish and English.
- Move runtime translations to six parity-checked JSON catalogues with English fallback and placeholder validation.

### Performance & Reliability
- Add staged installed-application discovery, persistent inventory caching and source-aware partial results.
- Keep last-known source entries when an optional provider times out, with clearer diagnostics instead of losing the whole list.
- Add store search caching, provider status reporting and responsive first-result rendering.

### UI & Updates
- Make update filters load update metadata on demand while keeping the complete installed inventory stable.
- Improve update group selection, source filtering, installed-app layouts and search interactions.
- Fix provider response races, stale update results and incorrect installed-application totals.

## 1.3.0 (Release Candidate 1) - Unreleased

### Security & Transaction Stability
- **Non-blocking Pipe I/O**: Resolved potential background stream pipe deadlocks using `select.select` for interleaved stdout/stderr draining.
- **Accurate Exit Status**: Prevented streaming operations from prematurely registering a success code (`0`) on abrupt process termination.
- **Cross-Runner Concurrency Coordination**: Enforced file-level locking (`flock`) across distinct `CommandRunner` instances alongside global transaction mutexes to prevent race conditions during native package manager operations.
- **Credential Lifecycle & Redaction**: Strict in-memory credential caching with 15-minute TTL and automatic sanitization of passwords and user home paths in error output and operation logs.

### UI Lifecycle & Responsiveness
- **Lingering Process Log Streaming**: Maintained stdout/stderr streaming to open dialogs during extended or lingering background draining.
- **Delayed Callback Guards**: Protected GTK window closing against delayed `GLib.idle_add` invocations, preventing duplicate finish notifications or calls on destroyed widgets.
- **Exception Scoping**: Resolved Python 3 exception variable unbinding across installer and store views.

### Packaging, Branding & Compatibility
- **SourceDock Rebrand**: Full rename of the application, repository, desktop metadata, icons, and Debian package from VoltApp to SourceDock.
- **Backward Compatibility**: Seamless upgrade path via Debian control directives (`Replaces: voltapp`, `Breaks: voltapp (<< 1.3.0)`, `Provides: voltapp`), retaining `voltapp` CLI alias and preserving user settings. (Note: End-to-end upgrade verification from an existing VoltApp installation remains pending disposable VM testing).
- **System Verification**: Verified on Zorin OS 18.1 (real host installation, UI navigation, and `apt` install/remove test lifecycle); the current Ubuntu 22.04 & 24.04 CI matrix runs 295 tests under Xvfb/Openbox.

## 1.2.0 - 2026-10-14 (Prepared Locally)

- Add responsive sidebar navigation, global search, GTK symbolic actions and neutral theme tokens.
- Add System/Light/Dark themes and retain TR/EN and 90/100/110/125 percent scale.
- Add discovery cards, table mode, categories, explicit source identity and local AppStream metadata.
- Add unified updates grouped into applications, system, firmware and runtimes, with firmware confirmation.
- Add read-only software sources and versioned application-list restoration previews.
- Add bounded, redacted operation history, export and clearing.
- Harden portable ownership, archive paths/links/limits and transactional archive replacement.
- Stop executing AppImage files during metadata inspection.
- Fix streaming timeouts, credential lifetime, critical cancellation and external process controls.
- Keep local package inspection off the GTK thread and show trust/access and APT simulation.
- Fix missing callback and translation regressions; add startup, workflow and adversarial tests.
- Align Python/GI CI, package versioning, desktop/AppStream validation and SHA-256 output.
- Replace the former character-based icon with an original lightning mark and include full GPLv3 text.

## 1.1.2

- Complete package row/detail/remove callbacks and verify main-window startup.

## 1.1.1

- Bump the package version so APT installs the newly built files.

## 1.1.0

- Application details and desktop action integration.
