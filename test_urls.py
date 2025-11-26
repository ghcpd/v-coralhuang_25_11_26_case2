"""
URL configuration for testing
Uses path() and re_path() instead of deprecated url()
"""

from django.urls import path, re_path
from django.contrib import admin
from django.http import HttpResponse, JsonResponse

# Simple test views
def index_view(request):
    """Simple index view for testing"""
    return HttpResponse("Dependency Modernization Test - Index")

def api_test_view(request):
    """Simple JSON API view for testing"""
    return JsonResponse({
        'status': 'success',
        'message': 'Django 5.1 API test',
        'version': '5.1.3'
    })

def year_archive_view(request, year):
    """Test view with path parameter"""
    return HttpResponse(f"Year: {year}")

def regex_view(request, slug):
    """Test view with regex slug parameter"""
    return HttpResponse(f"Slug: {slug}")

# URL patterns using Django 5.x path() and re_path()
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index_view, name='index'),
    path('api/test/', api_test_view, name='api_test'),
    path('articles/<int:year>/', year_archive_view, name='year_archive'),
    re_path(r'^regex/(?P<slug>[\w-]+)/$', regex_view, name='regex_pattern'),
]
