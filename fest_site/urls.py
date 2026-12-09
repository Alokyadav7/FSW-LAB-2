"""
URL configuration for fest_site project.
"""

from django.urls import include, path

urlpatterns = [
    path("", include("events.urls")),
]

handler404 = "events.views.custom_404"
