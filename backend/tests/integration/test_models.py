"""
Integration tests for Submission model.

Tests model behavior, database constraints, and indexes.
"""
import pytest
from datetime import date, timedelta

from apps.submissions.models import Submission
from tests.factories import SubmissionFactory


@pytest.mark.integration
@pytest.mark.django_db
class TestSubmissionModel:
    """Test Submission model database behavior."""

    @pytest.mark.usefixtures('clean_database')
    def test_create_submission(self):
        """Test creating submission with valid data."""
        data = dict(first_name='John', last_name='Doe', date=date(2025, 5, 1))

        submission = Submission.objects.create(**data)

        assert submission.id is not None
        assert submission.first_name == 'John'
        assert submission.last_name == 'Doe'
        assert submission.date == date(2025, 5, 1)
        assert submission.created_at is not None
        assert Submission.objects.count() == 1

    def test_str_representation(self):
        """Test __str__ method."""
        submission = SubmissionFactory(
            first_name='John',
            last_name='Doe',
            date=date(2025, 5, 1)
        )

        result = str(submission)

        assert result == 'John Doe - 2025-05-01'

    def test_repr_representation(self):
        """Test __repr__ method."""
        submission = SubmissionFactory(
            first_name='John',
            last_name='Doe',
            date=date(2025, 5, 1)
        )

        result = repr(submission)

        expected = f"<Submission(id={submission.id}, date=2025-05-01, name=John Doe)>"
        assert result == expected

    def test_default_ordering(self):
        """Test submissions are ordered by -date, first_name, last_name."""
        base_date = date(2025, 1, 1)
        sub1 = SubmissionFactory(first_name='Charlie', last_name='Williams', date=base_date)
        sub2 = SubmissionFactory(first_name='Alice', last_name='Smith', date=base_date)
        sub3 = SubmissionFactory(first_name='Bob', last_name='Jones', date=base_date + timedelta(days=1))

        submissions = list(Submission.objects.all())

        assert submissions[0].id == sub3.id
        assert submissions[1].id == sub2.id  # Alice
        assert submissions[2].id == sub1.id  # Charlie

    def test_created_at_auto_set(self):
        """Test created_at is automatically set on creation."""
        submission = SubmissionFactory()

        assert submission.created_at is not None
        from django.utils import timezone
        assert (timezone.now() - submission.created_at).seconds < 60
