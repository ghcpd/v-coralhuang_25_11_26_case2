from django.urls import path
from . import views

urlpatterns = [
    path("health", views.health, name="health"),
    path("stats", views.stats_view, name="stats"),
    path("stats-task", views.stats_task_view, name="stats-task"),
]
