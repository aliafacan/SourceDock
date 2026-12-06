# Windows backend

`WingetProvider` is the isolated Windows provider. It accepts the existing
runner abstraction for tests, validates package identifiers, and exposes
winget commands without importing GTK. Install App Installer/winget on
Windows before starting the UI.
