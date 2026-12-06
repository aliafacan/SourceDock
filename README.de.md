<div align="center">

[ **English** ](README.md) &nbsp;•&nbsp; [ **Türkçe** ](README.tr.md) &nbsp;•&nbsp; [ **Deutsch** ](README.de.md) &nbsp;•&nbsp; [ **Español** ](README.es.md) &nbsp;•&nbsp; [ **Português (BR)** ](README.pt_BR.md) &nbsp;•&nbsp; [ **Français** ](README.fr.md)

<br/>

<img src="assets/sourcedock_128.png" width="96" alt="SourceDock Logo" />

# SourceDock

**Eine native GTK-3-Anwendung und Paketverwaltung für Linux.**

[![SourceDock CI](https://github.com/aliafacan/SourceDock/actions/workflows/ci.yml/badge.svg)](https://github.com/aliafacan/SourceDock/actions) [![Lizenz: GPL-3.0](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)

</div>

SourceDock verwaltet Anwendungen und Pakete aus APT, Flatpak, Snap und lokalen Paketdateien in einer einzigen, responsiven Oberfläche. Die Anwendung arbeitet asynchron, zeigt Anbieterfehler transparent an und fordert erhöhte Rechte erst für die jeweilige bestätigte Aktion an.

## Neu in 2.1.0

- **Live-Verfolgung von Sammelaktualisierungen:** Jede Anwendung zeigt ihren belegten Status; Einzel- und Gesamtdetails sowie erneute Versuche für weiterhin verfügbare fehlgeschlagene Updates sind verfügbar.
- **Dauerhafte Tabellenspalten:** Breiten der installierten Anwendungen bleiben sprachunabhängig erhalten; gekürzte Werte werden beim Überfahren vollständig angezeigt.
- **Zuverlässige Snap-Daten und Verknüpfungsprüfung:** Lokale snapd-Ereignisse liefern die Datumswerte, ungültige Benutzer-Starter werden nach der Entfernung überprüft.

![Sammelaktualisierungen — erfolgreicher Lauf, helles Thema](docs/screenshots/v2.1.0/bulk-update-progress-success-light.png)
![Sammelaktualisierungen — erfolgreicher Lauf, dunkles Thema](docs/screenshots/v2.1.0/bulk-update-progress-success-dark.png)
![Sammelaktualisierungen — Teilerfolg, helles Thema](docs/screenshots/v2.1.0/bulk-update-progress-failure-light.png)
![Sammelaktualisierungen — Teilerfolg, dunkles Thema](docs/screenshots/v2.1.0/bulk-update-progress-failure-dark.png)

### Früher in 2.0.0

- **Mehrseitige Einstellungen & Aktualisierungsrichtlinie:** Unabhängige Prüfintervalle für APT/Nativ, Flatpak und Snap mit sofortiger Speicherung sowie Pause/Fortsetzen für `snapd`-Hintergrundupdates.
- **Festplatten- & Cache-Bereinigung:** APT-Cache, nicht benötigte Pakete, alte Snap-Revisionen und ungenutzte Flatpak-Laufzeiten detailliert prüfen und bereinigen.
- **Startprogramme (Autostart):** Getrennte Benutzer- & System-Tabs zum Verwalten, Bearbeiten, Testen und Hinzufügen von Autostart-Einträgen.

![Berechtigungen](docs/screenshots/v2.0.0/permissions-dark.png)
![Bereinigung](docs/screenshots/v2.0.0/cleanup-dark.png)
![Startprogramme](docs/screenshots/v2.0.0/autostart-light.png)

### Früher in 2.0.0

- **Anwendungsberechtigungen:** Ein neuer Dialog mit App-Symbol und Registerkarten zeigt Flatpak-, Snap- und native Sicherheitsinformationen. Für Flatpak lassen sich einzelne Ordner hinzufügen und entfernen; verfügbare Snap-Verbindungen lassen sich umschalten.
- **Zuverlässige Schalter:** Erst ein erfolgreicher Vorgang ändert den angezeigten Zustand. Bei abgebrochener Passwortabfrage oder Fehler bleibt der vorherige Zustand erhalten. Eine erfolgreiche Snap-Autorisierung wird bis zu 15 Minuten wiederverwendet.
- **Passende Oberfläche:** Schriftgrößen folgen der Anwendungsskalierung; Fensterknöpfe passen besser zu den übrigen Kopfzeilenknöpfen.

## Verbesserungen aus 1.4.11

- Schnellere Pacman-Paketzuordnung, robustere Update-Erkennung und Aktualisierung ausgewählter Pakete; APT-Korrekturen für Multiarch und Linux Mint.
- Verbesserte Fenstersteuerung unter KDE Plasma, Cinnamon und MATE sowie besser lesbare Vorgangsdetails.

## Verbesserungen aus 1.4.10

- **Schnellerer Start:** unveränderte Paketdatenbanken und Installationszeiger erlauben die Wiederverwendung der gespeicherten Liste. Externe Änderungen, ein abgelaufener Cache oder F5 lösen eine neue Suche aus. Antigravity wird anhand seiner endgültigen Fensterklasse zugeordnet.
- **Stabile Anwendungslisten:** nach Installation, Entfernung oder Update wird nur die betroffene Quelle abgeglichen, ohne die Seite neu zu laden oder Updates erneut zu prüfen.
- **Eigener Systemfilter:** installierte Flatpak-Laufzeitumgebungen und Snap-Basispakete bleiben unabhängig von Updates sichtbar. Gemeinsam genutzte Komponenten benötigen eine Warnung und die Eingabe des Paketnamens zur Entfernung.
- **Während Vorgängen weiterarbeiten:** Suche und Quellenfilter bleiben bedienbar. Verschiedene Paketverwaltungen können parallel arbeiten; Änderungen derselben Paketdatenbank werden sicher eingereiht.
- **Anwendungsquelle wechseln:** passende native, Flatpak- und Snap-Installationen werden erkannt. Wählen Sie eine zusätzliche Installation oder einen Quellenwechsel. Erst nach Installation und Prüfung der neuen Quelle wird die gewählte alte Kopie ohne purge entfernt. Profile und Sitzungen werden nicht automatisch übertragen.
- **Klarer Fortschritt:** ein gemessener Fortschrittsbalken, optionale Detailprotokolle, lesbare Dateiauswahl und verbesserte Symbole sowie Desktop-Zuordnung portabler Electron-Anwendungen.
- **Robuste Store-Suche:** Snap hat ein Zeitbudget von 15 Sekunden; schnellere Ergebnisse anderer Quellen erscheinen sofort. Zeitüberschreitungen zeigen übersetzte Wiederholungshinweise statt Rohbefehlen.

Mit [build.sh](build.sh) lassen sich die aktuellen Quellen paketieren und installieren. Das Skript prüft die Prüfsumme und installiert oder reinstalliert das Paket über APT; Administratorrechte werden nur zur Installation benötigt.

```bash
./build.sh
```

## Screenshots

Neue Aufnahmen aus Version 1.4.10: Hauptfenster mit 1366×768 Pixeln, Dialoge in ihrer eigenen Größe.

![Store und Entdecken](docs/screenshots/v2.0.0/discover-light.png)
![Installierte Anwendungen](docs/screenshots/v2.0.0/installed-dark.png)
![Update-Zentrale](docs/screenshots/v2.0.0/updates-dark.png)

### Anwendungsquelle wechseln

![Anwendungsquelle wechseln](docs/screenshots/v1.4.10/source-switch-dark-de.png)

### Gemeinsam genutzte Systemkomponenten

![Gemeinsam genutzte Systemkomponenten](docs/screenshots/v1.4.10/system-dark-de.png)

Aufgenommen mit SourceDock 1.4.10 und ausschließlich gelesenen Systemmetadaten; keine Paketvorgänge wurden ausgeführt.

## Funktionen

- Einheitliche Ansicht für installierte Anwendungen, Pakete, Updates und Store-Suche.
- Klare Bereiche für Store, installierte Anwendungen, Updates, Vorgänge, Systempakete, Paketinstallation, Einstellungen und Hilfe; Updates sind in Anwendungen, System, Runtimes und Firmware gegliedert.
- APT als primäre native Integration; DNF, Pacman und Zypper experimentell; Flatpak und Snap optional.
- Lokale `.deb`-Vorschau mit Version, Architektur, Abhängigkeiten und Installationsstatus.
- Dunkles, helles und System-Theme, Skalierung von 90–125 % und sechs Sprachen.
- Periodische GitHub-Release-Prüfung mit verifiziertem DEB-Self-Update über SHA-256.
- Sichere, nicht blockierende Transaktionen mit Sperren, Timeouts und geschütztem Passwort-Cache.

## Installation

Die aktuelle Version ist [SourceDock 2.1.0](https://github.com/aliafacan/SourceDock/releases/tag/v2.1.0). Lade die DEB-Datei und die SHA-256-Datei herunter:

```bash
sha256sum -c sourcedock_2.1.0_all.deb.sha256
sudo apt install ./sourcedock_2.1.0_all.deb
sourcedock
```

SourceDock kann neue Releases melden und die geprüfte DEB-Datei anschließend im bestehenden Paket- und Berechtigungsdialog öffnen. Die Installation erfolgt niemals still im Hintergrund; nach der Installation ist ein Neustart erforderlich.

### Deinstallation

SourceDock mit beibehaltenen Benutzereinstellungen entfernen:
```bash
sudo apt remove sourcedock
```

SourceDock einschließlich Paketkonfiguration und lokalem Cache vollständig entfernen:
```bash
sudo apt purge sourcedock
rm -rf ~/.cache/sourcedock ~/.config/sourcedock
sudo apt autoremove
```

Falls das alte `voltapp`-Paket installiert ist:
```bash
sudo apt purge voltapp
```

## Kompatibilität

- Zorin OS 18.1: reale Installation und APT-Lebenszyklus geprüft.
- Ubuntu 22.04 und 24.04: durch den CI-Workflow mit Xvfb/Openbox, unittest, Ruff, compileall und `.deb`-Build abgedeckt; ein aktuelles Remote-Ergebnis wird hier nicht behauptet.
- Debian 12: kompatibel; Debian 11 benötigt Python 3.10 oder neuer.
- Fedora, openSUSE und Arch: experimentell, native Paketierung noch nicht enthalten.

Details stehen in der [Kompatibilitätsmatrix](docs/COMPATIBILITY.md).

## Entwicklung

Voraussetzungen: Python 3.10+, PyGObject, GTK 3, Xvfb, Openbox und `dpkg-dev`.

```bash
python3 main.py
xvfb-run -a bash -c 'openbox >/dev/null 2>&1 & wm=$!; trap "kill $wm 2>/dev/null || true" EXIT; /usr/bin/python3 tools/run_tests.py --require-wm'
bash packaging/build_deb.sh dist
```

Weitere Dokumente: [Beitragsleitfaden](CONTRIBUTING.md), [Verhaltenskodex](CODE_OF_CONDUCT.md), [Sicherheitsrichtlinie](SECURITY.md), [Architektur](docs/ARCHITECTURE.md), [Lokalisierung](docs/LOCALIZATION.md), [Änderungsprotokoll](CHANGELOG.md) und [Lizenz](LICENSE).
