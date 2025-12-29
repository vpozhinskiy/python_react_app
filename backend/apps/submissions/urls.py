"""
URL configuration for submissions app.

Maps endpoints to views:
- POST /api/submit -> SubmissionView
- GET /api/history -> HistoryView
"""
from django.urls import path
from .views import SubmissionView, HistoryView, NamesView

app_name = 'submissions'

urlpatterns = [
    path('submit', SubmissionView.as_view(), name='submit'),
    path('history', HistoryView.as_view(), name='history'),
    path('names', NamesView.as_view(), name='names'),
]
