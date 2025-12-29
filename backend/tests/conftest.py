"""
Global pytest fixtures available to all tests.

Contains:
- Database fixtures
- Mock fixtures
- Common test data
"""
import pytest
from datetime import date, timedelta
from unittest.mock import Mock
from rest_framework.test import APIClient

from apps.submissions.models import Submission
from apps.submissions.repositories import SubmissionRepository
from apps.submissions.services import SubmissionService, HistoryService
from tests.factories import SubmissionFactory


@pytest.fixture
def api_client():
    """
    DRF API client for making HTTP requests.

    Usage in tests:
        def test_endpoint(api_client):
            response = api_client.post('/api/submit', data={...})
    """
    return APIClient()


@pytest.fixture
def today():
    """Current date for consistent testing."""
    return date.today()


@pytest.fixture
def yesterday(today):
    """Yesterday's date."""
    return today - timedelta(days=1)


@pytest.fixture
def last_week(today):
    """Date one week ago."""
    return today - timedelta(weeks=1)


@pytest.fixture
def submission_repository():
    """
    Real SubmissionRepository instance for integration tests.
    """
    return SubmissionRepository()


@pytest.fixture
def mock_submission_repository():
    """
    Mocked SubmissionRepository for unit tests.

    Returns a Mock with all methods pre-defined.
    """
    mock_repo = Mock(spec=SubmissionRepository)
    return mock_repo


@pytest.fixture
def submission_service(submission_repository):
    """
    Real SubmissionService with real repository (integration).
    """
    return SubmissionService(submission_repository)


@pytest.fixture
def mock_submission_service():
    """
    Mocked SubmissionService for API tests.
    """
    return Mock(spec=SubmissionService)


@pytest.fixture
def history_service(submission_repository):
    """
    Real HistoryService with real repository (integration).
    """
    return HistoryService(submission_repository)


@pytest.fixture
def mock_history_service():
    """
    Mocked HistoryService for API tests.
    """
    return Mock(spec=HistoryService)


# Database fixtures for common test scenarios

@pytest.fixture
@pytest.mark.django_db
def sample_submission():
    """
    Create a single submission in the database.
    """
    return SubmissionFactory(
        first_name='John',
        last_name='Doe',
        date=date(2025, 5, 1)
    )


@pytest.fixture
@pytest.mark.django_db
def multiple_submissions():
    """
    Create 10 submissions with varied data.
    """
    return SubmissionFactory.create_batch(10)


@pytest.fixture
@pytest.mark.django_db
def submissions_same_name():
    """
    Create multiple submissions with the same name but different dates.
    Useful for testing count calculations.
    """
    base_date = date(2025, 1, 1)
    submissions = []
    for i in range(5):
        sub = SubmissionFactory(
            first_name='Alice',
            last_name='Smith',
            date=base_date + timedelta(days=i)
        )
        submissions.append(sub)
    return submissions


@pytest.fixture
@pytest.mark.django_db
def clean_database(db):
    """Ensure database is clean before each test."""
    Submission.objects.all().delete()
    return db


@pytest.fixture
@pytest.mark.django_db
def submissions_for_filtering(clean_database):
    """
    Create a specific dataset for testing filtering logic.

    Creates:
    - 3 submissions for "Alice Smith" on different dates
    - 2 submissions for "Bob Jones" on different dates
    - 1 submission for "Charlie Williams"
    """
    base_date = date(2025, 1, 1)

    submissions = []

    # Alice Smith - 3 submissions
    for i in range(3):
        sub = SubmissionFactory(
            first_name='Alice',
            last_name='Smith',
            date=base_date + timedelta(days=i)
        )
        submissions.append(sub)

    # Bob Jones - 2 submissions
    for i in range(2):
        sub = SubmissionFactory(
            first_name='Bob',
            last_name='Jones',
            date=base_date + timedelta(days=i + 5)
        )
        submissions.append(sub)

    # Charlie Williams - 1 submission
    sub = SubmissionFactory(
        first_name='Charlie',
        last_name='Williams',
        date=base_date + timedelta(days=10)
    )
    submissions.append(sub)

    return submissions
