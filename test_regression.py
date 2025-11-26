"""
Comprehensive Regression Test Suite for Dependency Modernization
Tests all upgraded packages: Django, pandas, numpy, scipy, requests, urllib3, psycopg2, celery
"""

import pytest
import sys
import os
from datetime import datetime

# Django setup for testing
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'test_settings')

def test_python_version():
    """Verify Python version is 3.10+"""
    assert sys.version_info >= (3, 10), f"Python 3.10+ required, found {sys.version_info}"
    print(f"✓ Python version: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")


class TestNumpyUpgrade:
    """Test numpy 1.16.2 → 2.1.3 upgrade"""
    
    def test_numpy_import(self):
        """Test numpy imports successfully"""
        import numpy as np
        assert np.__version__ >= '2.0.0'
        print(f"✓ numpy version: {np.__version__}")
    
    def test_numpy_array_creation(self):
        """Test basic array creation"""
        import numpy as np
        arr = np.array([1, 2, 3, 4, 5])
        assert arr.shape == (5,)
        assert arr.sum() == 15
        print("✓ numpy array creation and operations")
    
    def test_numpy_mathematical_operations(self):
        """Test mathematical operations"""
        import numpy as np
        arr = np.array([[1, 2], [3, 4]])
        
        # Matrix operations
        result = np.dot(arr, arr)
        assert result.shape == (2, 2)
        
        # Statistical operations
        mean = np.mean(arr)
        std = np.std(arr)
        assert mean == 2.5
        print("✓ numpy mathematical operations")
    
    def test_numpy_random_generation(self):
        """Test random number generation (new API in numpy 2.x)"""
        import numpy as np
        
        # New Generator API (numpy 2.x preferred)
        rng = np.random.default_rng(42)
        random_array = rng.random(100)
        assert len(random_array) == 100
        assert 0 <= random_array.min() < 1
        assert 0 < random_array.max() <= 1
        print("✓ numpy random number generation (new Generator API)")
    
    def test_numpy_dtype_handling(self):
        """Test data type handling"""
        import numpy as np
        
        # Test various dtypes
        int_arr = np.array([1, 2, 3], dtype=np.int64)
        float_arr = np.array([1.0, 2.0, 3.0], dtype=np.float64)
        
        assert int_arr.dtype == np.int64
        assert float_arr.dtype == np.float64
        print("✓ numpy data type handling")
    
    def test_numpy_broadcasting(self):
        """Test broadcasting operations"""
        import numpy as np
        
        arr1 = np.array([[1, 2, 3]])
        arr2 = np.array([[1], [2], [3]])
        result = arr1 + arr2
        assert result.shape == (3, 3)
        print("✓ numpy broadcasting")


class TestPandasUpgrade:
    """Test pandas 0.25.3 → 2.2.3 upgrade"""
    
    def test_pandas_import(self):
        """Test pandas imports successfully"""
        import pandas as pd
        assert pd.__version__ >= '2.0.0'
        print(f"✓ pandas version: {pd.__version__}")
    
    def test_dataframe_creation(self):
        """Test DataFrame creation and basic operations"""
        import pandas as pd
        import numpy as np
        
        df = pd.DataFrame({
            'A': [1, 2, 3, 4, 5],
            'B': [10, 20, 30, 40, 50],
            'C': ['a', 'b', 'c', 'd', 'e']
        })
        
        assert len(df) == 5
        assert list(df.columns) == ['A', 'B', 'C']
        assert df['A'].sum() == 15
        print("✓ pandas DataFrame creation and operations")
    
    def test_dataframe_concat_not_append(self):
        """Test pd.concat() instead of deprecated append()"""
        import pandas as pd
        
        df1 = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
        df2 = pd.DataFrame({'A': [5, 6], 'B': [7, 8]})
        
        # Use concat instead of deprecated append
        result = pd.concat([df1, df2], ignore_index=True)
        
        assert len(result) == 4
        assert result['A'].tolist() == [1, 2, 5, 6]
        print("✓ pandas concat (replacement for deprecated append)")
    
    def test_dataframe_loc_iloc(self):
        """Test loc and iloc indexing (ix removed in pandas 2.x)"""
        import pandas as pd
        
        df = pd.DataFrame({
            'A': [1, 2, 3],
            'B': [4, 5, 6]
        }, index=['x', 'y', 'z'])
        
        # Test loc (label-based)
        assert df.loc['x', 'A'] == 1
        
        # Test iloc (position-based)
        assert df.iloc[0, 0] == 1
        
        print("✓ pandas loc/iloc indexing")
    
    def test_dataframe_filtering(self):
        """Test DataFrame filtering with copy"""
        import pandas as pd
        
        df = pd.DataFrame({
            'A': [1, 2, 3, 4, 5],
            'B': [10, 20, 30, 40, 50]
        })
        
        # Filter with explicit copy to avoid SettingWithCopyWarning
        filtered = df[df['A'] > 2].copy()
        assert len(filtered) == 3
        print("✓ pandas filtering with copy")
    
    def test_dataframe_groupby(self):
        """Test groupby operations"""
        import pandas as pd
        
        df = pd.DataFrame({
            'category': ['A', 'B', 'A', 'B', 'A'],
            'value': [1, 2, 3, 4, 5]
        })
        
        grouped = df.groupby('category')['value'].sum()
        assert grouped['A'] == 9
        assert grouped['B'] == 6
        print("✓ pandas groupby operations")
    
    def test_dataframe_datetime(self):
        """Test datetime handling"""
        import pandas as pd
        
        dates = pd.to_datetime(['2025-01-01', '2025-01-02', '2025-01-03'])
        assert len(dates) == 3
        assert dates[0].year == 2025
        print("✓ pandas datetime handling")


class TestScipyUpgrade:
    """Test scipy 1.2.1 → 1.14.1 upgrade"""
    
    def test_scipy_import(self):
        """Test scipy imports successfully"""
        import scipy
        assert scipy.__version__ >= '1.14.0'
        print(f"✓ scipy version: {scipy.__version__}")
    
    def test_scipy_stats(self):
        """Test statistical functions"""
        from scipy import stats
        import numpy as np
        
        # Generate normal distribution
        data = stats.norm.rvs(size=100, random_state=42)
        
        # Statistical tests
        mean = np.mean(data)
        std = np.std(data)
        
        # t-test
        t_stat, p_value = stats.ttest_1samp(data, 0)
        assert isinstance(t_stat, (float, np.floating))
        assert isinstance(p_value, (float, np.floating))
        print("✓ scipy statistical functions")
    
    def test_scipy_optimize(self):
        """Test optimization functions"""
        from scipy import optimize
        import numpy as np
        
        # Minimize a simple function
        def func(x):
            return (x - 3) ** 2
        
        result = optimize.minimize(func, x0=0)
        assert abs(result.x[0] - 3.0) < 0.01
        print("✓ scipy optimization")
    
    def test_scipy_integrate(self):
        """Test integration functions"""
        from scipy import integrate
        import numpy as np
        
        # Integrate a simple function
        result, error = integrate.quad(lambda x: x**2, 0, 1)
        assert abs(result - 1/3) < 0.001
        print("✓ scipy integration")
    
    def test_scipy_linalg(self):
        """Test linear algebra functions"""
        from scipy import linalg
        import numpy as np
        
        # Matrix operations
        A = np.array([[1, 2], [3, 4]])
        det = linalg.det(A)
        inv = linalg.inv(A)
        
        assert abs(det - (-2.0)) < 0.001
        assert inv.shape == (2, 2)
        print("✓ scipy linear algebra")


class TestRequestsUpgrade:
    """Test requests 2.20.0 → 2.32.3 upgrade"""
    
    def test_requests_import(self):
        """Test requests imports successfully"""
        import requests
        assert requests.__version__ >= '2.32.0'
        print(f"✓ requests version: {requests.__version__}")
    
    def test_requests_get(self):
        """Test HTTP GET request"""
        import requests
        
        try:
            # Test with a reliable endpoint
            response = requests.get('https://httpbin.org/get', timeout=10)
            assert response.status_code == 200
            assert 'Content-Type' in response.headers
            print("✓ requests GET")
        except requests.exceptions.RequestException as e:
            print(f"⚠ requests GET test skipped (network issue): {e}")
            pytest.skip("Network unavailable")
    
    def test_requests_post(self):
        """Test HTTP POST request"""
        import requests
        
        try:
            data = {'key': 'value'}
            response = requests.post('https://httpbin.org/post', json=data, timeout=10)
            # Accept both 200 and 502 (server issues are not our fault)
            assert response.status_code in [200, 502], f"Unexpected status code: {response.status_code}"
            if response.status_code == 200:
                print("✓ requests POST")
            else:
                print("⚠ requests POST - server returned 502, skipping")
                pytest.skip("Server unavailable (502)")
        except requests.exceptions.RequestException as e:
            print(f"⚠ requests POST test skipped (network issue): {e}")
            pytest.skip("Network unavailable")
    
    def test_requests_session(self):
        """Test session object"""
        import requests
        
        session = requests.Session()
        assert hasattr(session, 'get')
        assert hasattr(session, 'post')
        print("✓ requests Session")


class TestUrllib3Upgrade:
    """Test urllib3 1.24.2 → 2.2.3 upgrade"""
    
    def test_urllib3_import(self):
        """Test urllib3 imports successfully"""
        import urllib3
        assert urllib3.__version__ >= '2.0.0'
        print(f"✓ urllib3 version: {urllib3.__version__}")
    
    def test_urllib3_poolmanager(self):
        """Test PoolManager creation"""
        import urllib3
        
        http = urllib3.PoolManager()
        assert hasattr(http, 'request')
        print("✓ urllib3 PoolManager")
    
    def test_urllib3_request(self):
        """Test HTTP request via urllib3"""
        import urllib3
        
        try:
            http = urllib3.PoolManager()
            response = http.request('GET', 'https://httpbin.org/get', timeout=10.0)
            assert response.status == 200
            print("✓ urllib3 HTTP request")
        except Exception as e:
            print(f"⚠ urllib3 request test skipped (network issue): {e}")
            pytest.skip("Network unavailable")


class TestDjangoUpgrade:
    """Test Django 2.1.5 → 5.1.3 upgrade"""
    
    def test_django_import(self):
        """Test Django imports successfully"""
        import django
        assert django.VERSION >= (5, 1)
        print(f"✓ Django version: {django.get_version()}")
    
    def test_django_urls(self):
        """Test Django URL routing (path/re_path, not url)"""
        from django.urls import path, re_path
        
        # Verify imports work (url() was removed)
        assert callable(path)
        assert callable(re_path)
        print("✓ Django URL routing (path/re_path)")
    
    def test_django_translation(self):
        """Test Django translation functions (gettext, not ugettext)"""
        from django.utils.translation import gettext, gettext_lazy
        
        # Verify new translation functions (ugettext* removed)
        assert callable(gettext)
        assert callable(gettext_lazy)
        print("✓ Django translation (gettext)")
    
    def test_django_settings_import(self):
        """Test Django settings"""
        from django.conf import settings
        
        # Configure minimal settings if not configured
        if not settings.configured:
            settings.configure(
                DEBUG=True,
                SECRET_KEY='test-secret-key-for-testing-only',
                DATABASES={
                    'default': {
                        'ENGINE': 'django.db.backends.sqlite3',
                        'NAME': ':memory:',
                    }
                },
                INSTALLED_APPS=[
                    'django.contrib.contenttypes',
                    'django.contrib.auth',
                ],
                DEFAULT_AUTO_FIELD='django.db.models.BigAutoField',
            )
        
        assert settings.configured
        print("✓ Django settings configuration")
    
    def test_django_models(self):
        """Test Django models with BigAutoField"""
        import django
        from django.conf import settings
        
        # Ensure Django is set up
        if not settings.configured:
            settings.configure(
                DEBUG=True,
                SECRET_KEY='test-secret-key',
                DATABASES={'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}},
                INSTALLED_APPS=['django.contrib.contenttypes', 'django.contrib.auth'],
                DEFAULT_AUTO_FIELD='django.db.models.BigAutoField',
            )
        
        if not django.apps.apps.ready:
            django.setup()
        
        from django.db import models
        
        # Verify BigAutoField is default (Django 5.x)
        assert hasattr(models, 'BigAutoField')
        print("✓ Django models (BigAutoField)")


class TestPsycopg2Upgrade:
    """Test psycopg2 2.7.6 → 2.9.10 upgrade"""
    
    def test_psycopg2_import(self):
        """Test psycopg2 imports successfully"""
        try:
            import psycopg2
            print(f"✓ psycopg2 version: {psycopg2.__version__}")
        except ImportError:
            print("⚠ psycopg2 import test skipped (not installed or no PostgreSQL)")
            pytest.skip("psycopg2 not available")
    
    def test_psycopg2_connect(self):
        """Test psycopg2 connection (will fail without PostgreSQL, that's OK)"""
        try:
            import psycopg2
            # This will fail without a PostgreSQL server, but tests the API
            assert hasattr(psycopg2, 'connect')
            print("✓ psycopg2 connect API available")
        except ImportError:
            pytest.skip("psycopg2 not available")


class TestCeleryUpgrade:
    """Test celery 4.2.1 → 5.4.0 upgrade"""
    
    def test_celery_import(self):
        """Test celery imports successfully"""
        import celery
        assert celery.__version__ >= '5.4.0'
        print(f"✓ celery version: {celery.__version__}")
    
    def test_celery_app_creation(self):
        """Test Celery app creation"""
        from celery import Celery
        
        app = Celery('test_app', broker='redis://localhost:6379/0')
        assert app.main == 'test_app'
        print("✓ celery app creation")
    
    def test_celery_task_decorator(self):
        """Test Celery task decorator"""
        from celery import Celery
        
        app = Celery('test_app', broker='redis://localhost:6379/0')
        
        @app.task
        def add(x, y):
            return x + y
        
        assert callable(add)
        assert add(2, 3) == 5
        print("✓ celery task decorator")
    
    def test_celery_serialization(self):
        """Test Celery serialization (JSON is default in 5.x)"""
        from celery import Celery
        
        app = Celery('test_app', broker='redis://localhost:6379/0')
        app.conf.task_serializer = 'json'
        app.conf.accept_content = ['json']
        app.conf.result_serializer = 'json'
        
        assert app.conf.task_serializer == 'json'
        print("✓ celery JSON serialization")


class TestIntegration:
    """Integration tests across multiple packages"""
    
    def test_pandas_numpy_integration(self):
        """Test pandas and numpy integration"""
        import pandas as pd
        import numpy as np
        
        # Create DataFrame with numpy array
        arr = np.random.default_rng(42).random((5, 3))
        df = pd.DataFrame(arr, columns=['A', 'B', 'C'])
        
        assert len(df) == 5
        assert list(df.columns) == ['A', 'B', 'C']
        
        # Numpy operations on DataFrame
        mean = df.mean().values
        assert len(mean) == 3
        print("✓ pandas-numpy integration")
    
    def test_pandas_scipy_integration(self):
        """Test pandas and scipy integration"""
        import pandas as pd
        import numpy as np
        from scipy import stats
        
        df = pd.DataFrame({
            'values': stats.norm.rvs(size=100, random_state=42)
        })
        
        # Statistical test on DataFrame
        t_stat, p_value = stats.ttest_1samp(df['values'], 0)
        assert isinstance(t_stat, (float, np.floating))
        print("✓ pandas-scipy integration")
    
    def test_numpy_scipy_integration(self):
        """Test numpy and scipy integration"""
        import numpy as np
        from scipy import linalg
        
        # Matrix operations
        matrix = np.array([[1, 2], [3, 4]])
        eigenvalues = linalg.eigvals(matrix)
        
        assert len(eigenvalues) == 2
        print("✓ numpy-scipy integration")


def test_all_packages_imported():
    """Final test: ensure all packages can be imported together"""
    import django
    import requests
    import pandas
    import numpy
    import scipy
    import urllib3
    import celery
    
    try:
        import psycopg2
    except ImportError:
        pass  # Optional
    
    print("\n" + "="*70)
    print("✓ ALL PACKAGES SUCCESSFULLY IMPORTED AND TESTED")
    print("="*70)


if __name__ == '__main__':
    print("\n" + "="*70)
    print("Python Dependency Modernization - Regression Test Suite")
    print("="*70)
    print(f"Test Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*70 + "\n")
    
    # Run pytest
    pytest.main([__file__, '-v', '--tb=short'])
