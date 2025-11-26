from django.urls import include, path
from django.http import JsonResponse
from django.urls import path
import webapp.app.views as views

urlpatterns = [
    path('', views.health_check, name='health'),
    path('compute/', views.compute, name='compute'),
]
