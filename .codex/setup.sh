#!/bin/sh
set -eu

echo "TaildraggersKnowledge setup"

if command -v python3 >/dev/null 2>&1; then
  PYTHON_BIN="python3"
elif command -v python >/dev/null 2>&1; then
  PYTHON_BIN="python"
else
  echo "Python was not found. Install Python to run validation scripts."
  exit 0
fi

echo "Python: $($PYTHON_BIN --version 2>&1)"

if [ ! -d ".venv" ]; then
  echo "Creating local .venv"
  "$PYTHON_BIN" -m venv .venv || echo "Could not create .venv; continuing without it."
else
  echo ".venv already exists"
fi

if [ -f "requirements.txt" ]; then
  echo "requirements.txt found. Install dependencies manually or activate .venv first if desired."
else
  echo "No requirements.txt found; no dependencies to install."
fi

echo "Setup complete. No GitHub CLI commands were run."
