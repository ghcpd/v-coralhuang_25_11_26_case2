#!/bin/bash
# ============================================================================
# macOS Setup Script for Modernized Python Dependency Stack
# Supports Python 3.11+
# ============================================================================

set -e  # Exit on error

echo ""
echo "============================================================================"
echo "PYTHON DEPENDENCY MODERNIZATION - macOS SETUP"
echo "============================================================================"
echo ""

# Check for Python installation
echo "Checking for Python 3.11+..."
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 not found in PATH"
    echo "Please install Python 3.11 or later using:"
    echo "  brew install python@3.11"
    echo "or from https://www.python.org/"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "[OK] Found Python $PYTHON_VERSION"

# Parse version
MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

if [ "$MAJOR" -lt 3 ] || ([ "$MAJOR" -eq 3 ] && [ "$MINOR" -lt 11 ]); then
    echo "[ERROR] Python 3.11 or later required, found $PYTHON_VERSION"
    exit 1
fi

echo "[OK] Python version is compatible"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo "[WARNING] Virtual environment already exists"
    echo "Removing old environment..."
    rm -rf venv
fi

python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to create virtual environment"
    exit 1
fi
echo "[OK] Virtual environment created"
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to activate virtual environment"
    exit 1
fi
echo "[OK] Virtual environment activated"
echo ""

# Upgrade pip
echo "Upgrading pip, setuptools, and wheel..."
python -m pip install --upgrade pip setuptools wheel > /dev/null 2>&1 || {
    echo "[WARNING] Some upgrades may have failed, continuing anyway..."
}
echo "[OK] Package tools upgraded"
echo ""

# Install dependencies
echo "Installing modernized dependencies..."
echo ""

if [ -f "requirements-upgraded.txt" ]; then
    pip install -r requirements-upgraded.txt
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to install dependencies from requirements-upgraded.txt"
        exit 1
    fi
else
    echo "[ERROR] requirements-upgraded.txt not found"
    exit 1
fi

echo ""
echo "[OK] All dependencies installed successfully"
echo ""

# Display installed packages
echo "============================================================================"
echo "INSTALLED PACKAGES"
echo "============================================================================"
pip list
echo ""

# Run tests
echo "============================================================================"
echo "RUNNING REGRESSION TESTS"
echo "============================================================================"
echo ""

if [ -f "test_modernized_dependencies.py" ]; then
    python test_modernized_dependencies.py
    if [ $? -ne 0 ]; then
        echo "[WARNING] Some tests failed. See output above for details."
    else
        echo "[OK] All regression tests passed!"
    fi
else
    echo "[WARNING] test_modernized_dependencies.py not found, skipping tests"
fi

echo ""
echo "============================================================================"
echo "SETUP COMPLETE"
echo "============================================================================"
echo ""
echo "To activate the environment in future sessions, run:"
echo "  source venv/bin/activate"
echo ""
echo "To run tests:"
echo "  python test_modernized_dependencies.py"
echo ""
