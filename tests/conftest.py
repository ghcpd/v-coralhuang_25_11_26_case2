import os
import sys
from pathlib import Path

# add project root to python path so pytest-django can import the project package
root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root))
