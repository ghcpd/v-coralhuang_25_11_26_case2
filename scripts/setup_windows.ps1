#!/usr/bin/env pwsh
# Create and activate a venv, then install pinned deps
python -m venv venv
.\venv\Scripts\python.exe -m pip install --upgrade pip setuptools wheel
.\venv\Scripts\python.exe -m pip install -r requirements.txt

Write-Host "Setup complete. Run tests with: .\venv\Scripts\python.exe -m pytest -q"
