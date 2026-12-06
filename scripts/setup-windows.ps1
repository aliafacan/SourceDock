param(
    [Parameter(Mandatory = $true)][string]$MsysRoot,
    [switch]$InstallDependencies
)
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path -LiteralPath $MsysRoot).Path
$bash = Join-Path $root 'usr\bin\bash.exe'
if (-not (Test-Path -LiteralPath $bash -PathType Leaf)) { throw 'An existing MSYS2 development installation is required. Obtain it from https://www.msys2.org/ .' }
$packages = @('mingw-w64-ucrt-x86_64-python', 'mingw-w64-ucrt-x86_64-python-gobject', 'mingw-w64-ucrt-x86_64-gtk3', 'mingw-w64-ucrt-x86_64-librsvg', 'mingw-w64-ucrt-x86_64-adwaita-icon-theme')
Write-Host 'Development dependencies (not an end-user installer):'
$packages | ForEach-Object { Write-Host "  $_" }
if (-not $InstallDependencies) {
    Write-Host 'No changes made. Re-run with -InstallDependencies after approving these dependencies.'
    return
}
# Do not update only the package database: MSYS2 partial upgrades are unsupported.
# Keep pacman prompts: system updates and package licenses are user decisions.
& $bash --login -c 'pacman -Syu'
if ($LASTEXITCODE -ne 0) { throw 'MSYS2 update failed or requires restarting MSYS2. Complete the update and rerun.' }
# Only the fixed package allowlist above is embedded; no user path or input enters shell code.
& $bash --login -c ('pacman -S --needed ' + ($packages -join ' '))
if ($LASTEXITCODE -ne 0) { throw 'GTK dependency installation failed.' }
Write-Host 'Run scripts/run-windows.ps1 -RuntimeRoot <MSYS2>/ucrt64 -CheckOnly to validate.'
