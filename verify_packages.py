"""Quick verification script for installed packages"""
import sys

print("="*70)
print("Python Dependency Modernization - Package Verification")
print("="*70)
print(f"Python version: {sys.version}")
print()

# Test each package
packages = []

try:
    import django
    packages.append(f"✓ Django {django.get_version()}")
except ImportError as e:
    packages.append(f"✗ Django import failed: {e}")

try:
    import requests
    packages.append(f"✓ requests {requests.__version__}")
except ImportError as e:
    packages.append(f"✗ requests import failed: {e}")

try:
    import urllib3
    packages.append(f"✓ urllib3 {urllib3.__version__}")
except ImportError as e:
    packages.append(f"✗ urllib3 import failed: {e}")

try:
    import numpy as np
    packages.append(f"✓ numpy {np.__version__}")
except ImportError as e:
    packages.append(f"✗ numpy import failed: {e}")

try:
    import pandas as pd
    packages.append(f"✓ pandas {pd.__version__}")
except ImportError as e:
    packages.append(f"✗ pandas import failed: {e}")

try:
    import scipy
    packages.append(f"✓ scipy {scipy.__version__}")
except ImportError as e:
    packages.append(f"✗ scipy import failed: {e}")

try:
    import celery
    packages.append(f"✓ celery {celery.__version__}")
except ImportError as e:
    packages.append(f"✗ celery import failed: {e}")

try:
    import psycopg2
    packages.append(f"✓ psycopg2 {psycopg2.__version__}")
except ImportError as e:
    packages.append(f"⚠ psycopg2 not installed (optional): {e}")

print("Package Status:")
print("-"*70)
for pkg in packages:
    print(pkg)

print()
print("="*70)
success_count = sum(1 for p in packages if p.startswith("✓"))
total_core = 7  # Exclude psycopg2 from core count
print(f"Core packages installed: {success_count}/{total_core}")
print("="*70)
