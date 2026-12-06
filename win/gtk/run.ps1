$ErrorActionPreference = 'Stop'
$candidates = @(
    (Join-Path ${env:ProgramFiles} 'MSYS2\ucrt64.exe'),
    (Join-Path ${env:ProgramFiles(x86)} 'MSYS2\ucrt64.exe'),
    'C:\msys64\ucrt64.exe'
)
$ucrt = $candidates | Where-Object { $_ -and (Test-Path -LiteralPath $_) } | Select-Object -First 1
if (-not $ucrt) { throw 'MSYS2/UCRT64 bulunamadı; önce install-msys2-ucrt64.ps1 çalıştırın.' }

$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path.Replace('\', '/')
$script = "cd '$root' && bash win/gtk/run-ucrt64.sh"
& $ucrt -defterm -no-start -here -c $script @args
exit $LASTEXITCODE

