param([string]$RequirementsFile='requirements.txt')

Write-Host "Setting up virtual environment and installing dependencies from $RequirementsFile..."
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
pip install -r $RequirementsFile

Write-Host "Environment setup complete. Activate the venv with: .\\.venv\\Scripts\\Activate.ps1"
