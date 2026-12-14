# Relocation-safe launcher for the upstream Agent Slides cached in Phase 1.
# Invokes the Python module instead of .exe launchers with stale absolute paths.
$ErrorActionPreference = 'Stop'
$slidesArgs = $args
$projectRoot = Split-Path -Parent $PSScriptRoot
$sitePackages = Join-Path $PSScriptRoot '.uv-cache/archive-v0/-bdtvykec08JCkra/Lib/site-packages'
if (-not (Test-Path -LiteralPath (Join-Path $sitePackages 'slides_cli/cli.py'))) {
    throw 'Cached upstream Agent Slides is unavailable. Restore the Phase 1 runtime before running the CLI.'
}
$pythonCommand = Get-Command python -ErrorAction Stop
$previousPythonPath = $env:PYTHONPATH
$previousUtf8 = $env:PYTHONUTF8
Push-Location -LiteralPath $projectRoot
try {
    $env:PYTHONPATH = $sitePackages
    $env:PYTHONUTF8 = '1'
    & $pythonCommand.Source -m slides_cli.cli @slidesArgs
    $slidesExitCode = $LASTEXITCODE
} finally {
    $env:PYTHONPATH = $previousPythonPath
    $env:PYTHONUTF8 = $previousUtf8
    Pop-Location
}
exit $slidesExitCode
