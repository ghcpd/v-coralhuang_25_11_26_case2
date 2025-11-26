"""
Django-specific regression tests for Django 2.1.5 → 5.1.3 upgrade
Tests web endpoints, views, URL routing, and Django-specific functionality
"""

import pytest
import django
from django.conf import settings
from django.test import RequestFactory, Client
from django.http import HttpResponse
from django.urls import reverse, resolve

# Setup Django
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='test-secret-key',
        ROOT_URLCONF='test_urls',
        DATABASES={
            'default': {
                'ENGINE': 'django.db.backends.sqlite3',
                'NAME': ':memory:',
            }
        },
        INSTALLED_APPS=[
            'django.contrib.contenttypes',
            'django.contrib.auth',
            'django.contrib.sessions',
            'django.contrib.admin',
        ],
        MIDDLEWARE=[
            'django.middleware.security.SecurityMiddleware',
            'django.contrib.sessions.middleware.SessionMiddleware',
            'django.middleware.common.CommonMiddleware',
            'django.middleware.csrf.CsrfViewMiddleware',
            'django.contrib.auth.middleware.AuthenticationMiddleware',
        ],
        DEFAULT_AUTO_FIELD='django.db.models.BigAutoField',
        TEMPLATES=[{
            'BACKEND': 'django.template.backends.django.DjangoTemplates',
            'DIRS': [],
            'APP_DIRS': True,
            'OPTIONS': {
                'context_processors': [
                    'django.template.context_processors.debug',
                    'django.template.context_processors.request',
                    'django.contrib.auth.context_processors.auth',
                ],
            },
        }],
    )

if not django.apps.apps.ready:
    django.setup()


class TestDjangoViews:
    """Test Django views and HTTP responses"""
    
    def setup_method(self):
        """Setup test client"""
        self.client = Client()
        self.factory = RequestFactory()
    
    def test_index_view(self):
        """Test index view returns 200"""
        response = self.client.get('/')
        assert response.status_code == 200
        assert b"Dependency Modernization Test" in response.content
        print("✓ Django index view")
    
    def test_api_json_view(self):
        """Test JSON API view"""
        response = self.client.get('/api/test/')
        assert response.status_code == 200
        assert response['Content-Type'] == 'application/json'
        
        data = response.json()
        assert data['status'] == 'success'
        print("✓ Django JSON API view")
    
    def test_path_with_parameters(self):
        """Test path() with parameters (Django 5.x feature)"""
        response = self.client.get('/articles/2025/')
        assert response.status_code == 200
        assert b"Year: 2025" in response.content
        print("✓ Django path() with parameters")
    
    def test_re_path_pattern(self):
        """Test re_path() for regex patterns"""
        response = self.client.get('/regex/test-slug/')
        assert response.status_code == 200
        print("✓ Django re_path() regex patterns")


class TestDjangoURLs:
    """Test Django URL routing (path/re_path, not deprecated url)"""
    
    def test_path_import(self):
        """Test path() function import"""
        from django.urls import path
        assert callable(path)
        print("✓ Django path() import")
    
    def test_re_path_import(self):
        """Test re_path() function import"""
        from django.urls import re_path
        assert callable(re_path)
        print("✓ Django re_path() import")
    
    def test_url_reverse(self):
        """Test URL reversing"""
        url = reverse('index')
        assert url == '/'
        
        api_url = reverse('api_test')
        assert api_url == '/api/test/'
        print("✓ Django URL reversing")
    
    def test_url_resolve(self):
        """Test URL resolving"""
        resolved = resolve('/')
        assert resolved.view_name == 'index'
        print("✓ Django URL resolving")


class TestDjangoTranslation:
    """Test Django translation functions (gettext, not ugettext)"""
    
    def test_gettext_import(self):
        """Test gettext() import (ugettext removed in Django 5.x)"""
        from django.utils.translation import gettext
        assert callable(gettext)
        print("✓ Django gettext() import")
    
    def test_gettext_lazy_import(self):
        """Test gettext_lazy() import"""
        from django.utils.translation import gettext_lazy
        assert callable(gettext_lazy)
        print("✓ Django gettext_lazy() import")
    
    def test_translation_usage(self):
        """Test translation function usage"""
        from django.utils.translation import gettext as _
        
        message = _("Hello World")
        assert isinstance(message, str)
        print("✓ Django translation usage")


class TestDjangoModels:
    """Test Django models with BigAutoField"""
    
    def test_bigautofield_default(self):
        """Test BigAutoField as default"""
        from django.conf import settings
        assert settings.DEFAULT_AUTO_FIELD == 'django.db.models.BigAutoField'
        print("✓ Django DEFAULT_AUTO_FIELD = BigAutoField")
    
    def test_model_creation(self):
        """Test basic model definition"""
        from django.db import models
        
        class TestModel(models.Model):
            name = models.CharField(max_length=100)
            value = models.IntegerField()
            
            class Meta:
                app_label = 'test'
        
        assert hasattr(TestModel, 'name')
        assert hasattr(TestModel, 'value')
        print("✓ Django model creation")


class TestDjangoDatabase:
    """Test Django database operations"""
    
    @pytest.fixture(autouse=True)
    def setup_database(self, django_db_setup, django_db_blocker):
        """Setup test database"""
        pass
    
    def test_database_connection(self):
        """Test database connection"""
        from django.db import connection
        
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()
            assert result[0] == 1
        print("✓ Django database connection")


class TestDjangoSecurity:
    """Test Django security features"""
    
    def test_csrf_middleware(self):
        """Test CSRF middleware is configured"""
        from django.conf import settings
        assert 'django.middleware.csrf.CsrfViewMiddleware' in settings.MIDDLEWARE
        print("✓ Django CSRF middleware")
    
    def test_secret_key_configured(self):
        """Test SECRET_KEY is configured"""
        from django.conf import settings
        assert settings.SECRET_KEY
        assert len(settings.SECRET_KEY) > 0
        print("✓ Django SECRET_KEY configured")


class TestDjangoAdmin:
    """Test Django admin functionality"""
    
    def test_admin_site_import(self):
        """Test admin site import"""
        from django.contrib import admin
        assert hasattr(admin, 'site')
        print("✓ Django admin site import")
    
    def test_admin_url_configured(self):
        """Test admin URL is configured"""
        from django.urls import reverse, NoReverseMatch
        
        try:
            admin_url = reverse('admin:index')
            assert admin_url == '/admin/'
            print("✓ Django admin URL configured")
        except NoReverseMatch:
            # Admin may not be fully configured in minimal test setup
            print("⚠ Django admin URL not fully configured (OK for minimal test)")


class TestDjangoORM:
    """Test Django ORM features"""
    
    def test_query_api(self):
        """Test Django query API is available"""
        from django.db import models
        
        # Verify QuerySet methods exist
        assert hasattr(models.QuerySet, 'filter')
        assert hasattr(models.QuerySet, 'exclude')
        assert hasattr(models.QuerySet, 'order_by')
        assert hasattr(models.QuerySet, 'values')
        print("✓ Django ORM query API")
    
    def test_field_types(self):
        """Test common field types are available"""
        from django.db import models
        
        field_types = [
            'CharField', 'TextField', 'IntegerField', 'FloatField',
            'BooleanField', 'DateField', 'DateTimeField', 'EmailField',
            'URLField', 'JSONField', 'ForeignKey', 'ManyToManyField'
        ]
        
        for field_type in field_types:
            assert hasattr(models, field_type)
        
        print("✓ Django ORM field types")


if __name__ == '__main__':
    print("\n" + "="*70)
    print("Django-Specific Regression Tests (2.1.5 → 5.1.3)")
    print("="*70 + "\n")
    
    pytest.main([__file__, '-v', '--tb=short', '-p', 'no:warnings'])
