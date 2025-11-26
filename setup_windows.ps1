# PowerShell setup script for Windows
$venv = ".\.venv"
python -m venv $venv
& $venv\Scripts\Activate.ps1
python -m pip install -U pip setuptools wheel
python -m pip install -r requirements.updated.txt
python -m pip install -r requirements.updated.txt
