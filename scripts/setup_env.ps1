param(
    [switch]$RunTests
)

$ErrorActionPreference = 'Stop'

$venvPath = Join-Path $PSScriptRoot '..' '.venv'
if (-not (Test-Path $venvPath)) {
    Write-Host "Creating virtual environment..."
    py -3.10 -m venv $venvPath
}

$python = Join-Path $venvPath 'Scripts' 'python.exe'
$pip = Join-Path $venvPath 'Scripts' 'pip.exe'

& $python -m pip install --upgrade pip
& $pip install -r (Join-Path $PSScriptRoot '..' 'requirements-dev.txt')

# Run Django migrations (SQLite)
$managePy = Join-Path $PSScriptRoot '..' 'modernapp' 'manage.py'
& $python $managePy migrate

if ($RunTests) {
    & $python -m pytest
}
