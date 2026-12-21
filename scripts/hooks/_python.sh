# Sourced by hooks: run_py runs a Python 3.12 interpreter.
# The guards are standard-library only, so any 3.12 interpreter works.
run_py() {
  if [ -x "$ROOT/.venv/Scripts/python.exe" ]; then
    "$ROOT/.venv/Scripts/python.exe" "$@"
  elif [ -x "$ROOT/.venv/bin/python" ]; then
    "$ROOT/.venv/bin/python" "$@"
  elif command -v py >/dev/null 2>&1; then
    py -3.12 "$@"
  else
    python3 "$@"
  fi
}
