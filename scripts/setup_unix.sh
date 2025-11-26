#!/usr/bin/env bash
set -euo pipefail

python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt || echo "Some heavy packages may fail to build on this platform — consider installing platform wheels or using Python 3.10/3.11."

echo "Setup complete. Run tests with: venv/bin/python -m pytest -q"
