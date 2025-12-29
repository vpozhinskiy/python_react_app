"""
URL Configuration for the project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('apps.submissions.urls')),
    path('health/', include('health.urls')),
]
