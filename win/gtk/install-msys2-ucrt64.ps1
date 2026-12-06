$ErrorActionPreference = 'Stop'

$candidates = @(
    (Join-Path ${env:ProgramFiles} 'MSYS2\ucrt64.exe'),
    (Join-Path ${env:ProgramFiles(x86)} 'MSYS2\ucrt64.exe'),
    'C:\msys64\ucrt64.exe'
)
$ucrt = $candidates | Where-Object { $_ -and (Test-Path -LiteralPath $_) } | Select-Object -First 1
if (-not $ucrt) {
    throw 'MSYS2 bulunamadı. https://www.msys2.org/ adresinden MSYS2 kurup tekrar çalıştırın.'
}

$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path.Replace('\', '/')
$bashScript = @"
set -e
pacman -Sy --needed --noconfirm
pacman -S --needed --noconfirm mingw-w64-ucrt-x86_64-python mingw-w64-ucrt-x86_64-python-gobject mingw-w64-ucrt-x86_64-gtk3 mingw-w64-ucrt-x86_64-gdk-pixbuf2 mingw-w64-ucrt-x86_64-librsvg
echo 'MSYS2/UCRT64 GTK bağımlılıkları hazır.'
"@

& $ucrt -defterm -no-start -here -c $bashScript
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Host "Kaynak kökü: $root"

