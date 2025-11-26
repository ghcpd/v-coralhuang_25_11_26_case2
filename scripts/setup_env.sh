#!/usr/bin/env bash
set -euo pipefail

RUN_TESTS=${RUN_TESTS:-0}
ROOT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
cd "$ROOT_DIR"

if [ ! -d .venv ]; then
  python3 -m venv .venv
fi

# shellcheck source=/dev/null
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements-dev.txt

python modernapp/manage.py migrate

if [ "$RUN_TESTS" -eq 1 ] || [ "${1:-}" = "--run-tests" ]; then
  pytest
fi
