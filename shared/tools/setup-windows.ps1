# One-time setup of this project on Windows 10/11 (README.md -> Setting up on Windows). Safe to run again.
#   powershell -ExecutionPolicy Bypass -File shared\tools\setup-windows.ps1
# What it does:
#   1. installs Python 3.15 and Node.js LTS with winget (skipped if present). 3.15 is required: it runs in UTF-8
#      mode by default, and the project's `python3 -I` commands ignore the PYTHONUTF8 variable (-I implies -E).
#   2. puts that Python first on the user PATH and makes a python3.exe next to python.exe, because every project
#      file and .claude/launch.json call `python3` and Windows' own python3 only opens the Microsoft Store.
#   3. installs Pillow, then checks `python3 -I` is 3.15+ in UTF-8 mode and runs job.py.
# Line endings need nothing: .gitattributes (`* -text`) keeps them as committed.
$ErrorActionPreference = 'Stop'
$Root = Resolve-Path (Join-Path $PSScriptRoot '..\..')

function Refresh-Path {
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' +
                [Environment]::GetEnvironmentVariable('Path', 'User')
}

function Find-Python315 {
    # The py launcher knows every python.org install, whatever the PATH says.
    if (-not (Get-Command py -ErrorAction SilentlyContinue)) { return $null }
    # PowerShell 5.1 turns a native command's stderr into an error under 'Stop': ask in a 'Continue' scope.
    $ErrorActionPreference = 'Continue'
    $exe = & py -3.15 -c "import sys; print(sys.executable)" 2>$null
    if ($LASTEXITCODE -eq 0 -and $exe) { return "$exe".Trim() }
    return $null
}

Write-Host '== 1. Python 3.15 and Node.js'
if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
    throw 'winget is missing: install "App Installer" from the Microsoft Store, then run this again.'
}
$python = Find-Python315
if (-not $python) {
    winget install --id Python.Python.3.15 -e --accept-package-agreements --accept-source-agreements
    Refresh-Path
    $python = Find-Python315
}
if (-not $python) {
    throw 'Python 3.15 not found after installing. Install it from https://www.python.org/downloads/ (tick "py launcher"), then run this again.'
}
Write-Host "   Python: $python"
if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    winget install --id OpenJS.NodeJS.LTS -e --accept-package-agreements --accept-source-agreements
    Refresh-Path
}

Write-Host '== 2. python3 on the PATH'
$dir = Split-Path $python
$py3 = Join-Path $dir 'python3.exe'
if (-not (Test-Path $py3)) { Copy-Item $python $py3; Write-Host "   made $py3" }
# User PATH comes after the system PATH; within it, our entries go ahead of WindowsApps (the Store stubs).
$user = [Environment]::GetEnvironmentVariable('Path', 'User')
$parts = @($user -split ';' | Where-Object { $_ -and $_ -ne $dir -and $_ -ne (Join-Path $dir 'Scripts') })
$new = (@($dir, (Join-Path $dir 'Scripts')) + $parts) -join ';'
if ($new -ne $user) {
    [Environment]::SetEnvironmentVariable('Path', $new, 'User')
    Write-Host '   put Python first on the user PATH'
}
Refresh-Path

Write-Host '== 3. Pillow and checks'
& python3 -m pip install --quiet --upgrade pillow
if ($LASTEXITCODE -ne 0) { throw 'pip install pillow failed (see above).' }
$found = (Get-Command python3).Source
if ($found -ne $py3) { throw "python3 resolves to $found, not $py3. Remove that one from the PATH, or turn it off in Settings > Apps > Advanced app settings > App execution aliases, then run this again." }
$check = & python3 -I -c "import sys, PIL; print(sys.version_info >= (3, 15) and sys.flags.utf8_mode == 1)"
if ("$check".Trim() -ne 'True') { throw 'python3 -I is not Python 3.15+ in UTF-8 mode.' }
Push-Location $Root
try {
    $out = & python3 -I shared/tools/job.py lunch-talks Belize
    $code = $LASTEXITCODE
    $out | Select-Object -First 5 | Write-Host
    if ($code -ne 0) { throw 'job.py failed (see above).' }
} finally { Pop-Location }

Write-Host ''
Write-Host 'Done. Quit the Claude app completely (and close this window) so they pick up the new PATH, then reopen.'
