#!/usr/bin/env bash
REQ_FILE=${1:-requirements.txt}
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install -r "$REQ_FILE"
echo "Environment setup complete. Activate the venv with: source .venv/bin/activate"
