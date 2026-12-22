@echo off
rem Starts the learning app; works from any folder, also by double-click.
uv run --project "%~dp0." stacklab learn
if errorlevel 1 pause
