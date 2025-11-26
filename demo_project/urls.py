from django.urls import path, include

urlpatterns = [
    path('', include('demo_project.core.urls')),
]
