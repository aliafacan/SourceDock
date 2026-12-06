param(
    [string]$RuntimeRoot = $env:SOURCEDOCK_RUNTIME,
    [switch]$CheckOnly
)
$ErrorActionPreference = 'Stop'
if (-not $RuntimeRoot) { throw 'Specify -RuntimeRoot pointing to the UCRT64 runtime directory, or set SOURCEDOCK_RUNTIME.' }
$runtime = (Resolve-Path -LiteralPath $RuntimeRoot).Path
$python = Join-Path $runtime 'bin\python.exe'
if (-not (Test-Path -LiteralPath $python -PathType Leaf)) { throw "Compatible runtime Python not found: $python" }
$repo = Split-Path -Parent $PSScriptRoot
$env:PYGI_DLL_PATH = Join-Path $runtime 'bin'
$env:GI_TYPELIB_PATH = Join-Path $runtime 'lib\girepository-1.0'
$env:GSETTINGS_SCHEMA_DIR = Join-Path $runtime 'share\glib-2.0\schemas'
$env:XDG_DATA_DIRS = Join-Path $runtime 'share'
$env:PATH = (Join-Path $runtime 'bin') + ';' + $env:PATH
$env:PYTHONPATH = $repo
$env:GDK_BACKEND = 'win32'
$env:GTK_THEME = 'Adwaita'
$env:_SOURCEDOCK_CLEAN_ENV = '1'
Push-Location -LiteralPath $repo
try {
    if ($CheckOnly) {
        & $python -c "import sys, gi; gi.require_version('Gtk', '3.0'); from gi.repository import Gtk, Gdk, GdkPixbuf, Gio; print(sys.version); print('GTK', Gtk.get_major_version(), Gtk.get_minor_version(), Gtk.get_micro_version()); print('Native runtime imports OK')"
    } else {
        & $python -m win.gtk.windows_entry
    }
    if ($LASTEXITCODE -ne 0) { throw "SourceDock exited with code $LASTEXITCODE" }
} finally { Pop-Location }
