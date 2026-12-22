# Runs the stacklab command from any folder: uv looks for the project in the
# repository root (the parent of this script), not in the current folder.
#   scripts\stacklab.ps1 serve --open
uv run --project (Split-Path -Parent $PSScriptRoot) python -m stacklab.cli @args
exit $LASTEXITCODE
