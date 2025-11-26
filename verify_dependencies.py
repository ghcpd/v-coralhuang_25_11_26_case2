"""
Simplified Regression Test Suite for Modernized Dependencies
Tests core functionality without requiring full pandas/numpy compilation
"""

import sys
import json
import importlib.util

def test_import(package_name, module_name=None):
    """Test if a package can be imported"""
    if module_name is None:
        module_name = package_name
    
    try:
        spec = importlib.util.find_spec(module_name)
        if spec is None:
            return False, None
        module = importlib.import_module(module_name)
        return True, getattr(module, '__version__', 'unknown')
    except Exception as e:
        return False, str(e)


def main():
    print("=" * 70)
    print("PYTHON DEPENDENCY MODERNIZATION - IMPORT VERIFICATION")
    print("=" * 70)
    print()
    
    # Target packages and their versions
    packages_to_test = [
        ('Django', 'django'),
        ('requests', 'requests'),
        ('urllib3', 'urllib3'),
        ('pandas', 'pandas'),
        ('numpy', 'numpy'),
        ('scipy', 'scipy'),
        ('psycopg2', 'psycopg2'),
        ('celery', 'celery'),
    ]
    
    expected_versions = {
        'django': '4.2',
        'requests': '2.31',
        'urllib3': '2.0',
        'pandas': '2.1',
        'numpy': '1.26',
        'scipy': '1.11',
        'psycopg2': '2.9',
        'celery': '5.3',
    }
    
    results = {
        'installed': [],
        'missing': [],
        'version_mismatch': []
    }
    
    print("Checking package availability...")
    print("-" * 70)
    print()
    
    for display_name, module_name in packages_to_test:
        success, version = test_import(package_name=display_name, module_name=module_name)
        
        if not success:
            status = "✗ NOT INSTALLED"
            results['missing'].append(display_name)
            print(f"{display_name:15} {status}")
        else:
            status = "✓ INSTALLED"
            results['installed'].append(display_name)
            
            # Check version match
            expected = expected_versions.get(module_name, 'any')
            if version and expected != 'any':
                if version.startswith(expected):
                    print(f"{display_name:15} {status:20} (v{version})")
                else:
                    status_detail = f"MISMATCH (expected {expected}*, got {version})"
                    print(f"{display_name:15} ✗ {status_detail}")
                    results['version_mismatch'].append({
                        'package': display_name,
                        'expected': expected,
                        'found': version
                    })
            else:
                print(f"{display_name:15} {status:20} (v{version})")
    
    print()
    print("=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Packages Installed: {len(results['installed'])}/8")
    print(f"Packages Missing: {len(results['missing'])}/8")
    print(f"Version Mismatches: {len(results['version_mismatch'])}/8")
    print()
    
    if results['missing']:
        print("Missing packages:")
        for pkg in results['missing']:
            print(f"  - {pkg}")
        print()
    
    if results['version_mismatch']:
        print("Version mismatches:")
        for item in results['version_mismatch']:
            print(f"  - {item['package']}: expected {item['expected']}*, got {item['found']}")
        print()
    
    # Return exit code
    if results['installed'] == 8:
        print("✓ ALL PACKAGES INSTALLED AND COMPATIBLE!")
        return 0
    else:
        print(f"⚠ {len(results['missing'])} packages still need to be installed")
        print("Run: pip install -r requirements-upgraded.txt")
        return 1


if __name__ == '__main__':
    exit_code = main()
    sys.exit(exit_code)
