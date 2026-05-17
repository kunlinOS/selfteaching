$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $projectRoot
$runtimeDir = Join-Path $projectRoot ".jupyter-runtime"
New-Item -ItemType Directory -Force -Path $runtimeDir | Out-Null
$env:JUPYTER_RUNTIME_DIR = $runtimeDir

& "$projectRoot\.venv\Scripts\python.exe" -m jupyter lab
