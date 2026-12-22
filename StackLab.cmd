@echo off
rem Starts the learning app; works from any folder, also by double-click.
rem Everything it needs is on this machine, so uv stays offline. The internet is used only if a package is missing.
rem This file is plain ASCII: cmd.exe misreads its own lines after a code page change.
uv run --frozen --offline --project "%~dp0." python -c "import stacklab" >nul 2>&1
if errorlevel 1 (
  echo StackLab: hianyzo csomagok letoltese, ehhez most internet kell.
  uv sync --frozen --project "%~dp0."
)
uv run --frozen --offline --project "%~dp0." python -m stacklab.cli learn
if errorlevel 1 pause
