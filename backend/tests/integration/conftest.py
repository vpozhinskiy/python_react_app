"""Fixtures specific to integration tests."""
import pytest
from datetime import date, timedelta

from tests.factories import SubmissionFactory


@pytest.fixture
@pytest.mark.django_db
def clean_database(db):
    """Ensure database is clean before each test."""
    from apps.submissions.models import Submission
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
