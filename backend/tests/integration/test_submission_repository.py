"""
Integration tests for SubmissionRepository.

Tests database operations with real PostgreSQL database.
"""
import pytest
from datetime import date, timedelta

from apps.submissions.repositories import SubmissionRepository
from apps.submissions.dto import HistoryFilterDTO
from apps.submissions.models import Submission
from tests.factories import SubmissionFactory, SubmissionDTOFactory


@pytest.mark.integration
@pytest.mark.django_db
class TestSubmissionRepository:
    """Test suite for SubmissionRepository database operations."""

    @pytest.mark.usefixtures('clean_database')
    def test_save_creates_submission(self):
        """
        Test save method creates submission in database.

        Verifies:
        - Submission is created
        - All fields are correctly saved
        - created_at is auto-populated
        """
        repository = SubmissionRepository()
        dto = SubmissionDTOFactory(
            first_name='John',
            last_name='Doe',
            date=date(2025, 5, 1)
        )

        submission = repository.save(dto)

        assert submission.id is not None
        assert submission.first_name == 'John'
        assert submission.last_name == 'Doe'
        assert submission.date == date(2025, 5, 1)
        assert submission.created_at is not None
        assert Submission.objects.count() == 1
        db_submission = Submission.objects.first()
        assert db_submission.id == submission.id

    @pytest.mark.usefixtures('submissions_for_filtering')
    def test_get_filtered_history_no_filters(self):
        """
        Test get_filtered_history returns all submissions <= date.

        Verifies:
        - Returns all submissions on or before filter date
        - Ordered by date DESC, first_name, last_name
        """
        repository = SubmissionRepository()
        filter_dto = HistoryFilterDTO(date=date(2025, 1, 15))

        results = repository.get_filtered_history(filter_dto, limit=10)

        assert len(results) == 6
        assert results[0].date >= results[1].date

    @pytest.mark.usefixtures('submissions_for_filtering')
    def test_get_filtered_history_with_name_filters(self):
        """
        Test filtering by first_name and last_name.

        Verifies:
        - Only matching submissions returned
        """
        repository = SubmissionRepository()
        filter_dto = HistoryFilterDTO(
            date=date(2025, 1, 15),
            first_name='Alice',
            last_name='Smith'
        )

        results = repository.get_filtered_history(filter_dto, limit=10)

        assert len(results) == 3
        for result in results:
            assert result.first_name == 'Alice'
            assert result.last_name == 'Smith'

    @pytest.mark.usefixtures('clean_database')
    def test_get_filtered_history_count_calculation(self):
        """
        Test count field is correctly calculated.

        Count = number of submissions with same name and earlier date.
        """
        repository = SubmissionRepository()
        base_date = date(2025, 1, 1)
        for i in range(5):
            SubmissionFactory(
                first_name='Alice',
                last_name='Smith',
                date=base_date + timedelta(days=i)
            )
        filter_dto = HistoryFilterDTO(date=base_date + timedelta(days=10))

        results = repository.get_filtered_history(filter_dto, limit=10)

        assert len(results) == 5
        assert results[0].date == base_date + timedelta(days=4)
        assert results[0].count == 4
        assert results[4].date == base_date
        assert results[4].count == 0

    @pytest.mark.usefixtures('submissions_for_filtering')
    def test_get_filtered_history_respects_limit(self):
        """Test limit parameter restricts number of results."""
        repository = SubmissionRepository()
        filter_dto = HistoryFilterDTO(date=date(2025, 1, 15))

        results = repository.get_filtered_history(filter_dto, limit=3)

        assert len(results) == 3

    @pytest.mark.usefixtures('submissions_for_filtering')
    def test_get_total_count_no_filters(self):
        """Test total count without filters."""
        repository = SubmissionRepository()
        filter_dto = HistoryFilterDTO(date=date(2025, 1, 15))

        count = repository.get_total_count(filter_dto)

        assert count == 6

    @pytest.mark.usefixtures('submissions_for_filtering')
    def test_get_total_count_with_filters(self):
        """Test total count with name filters."""
        repository = SubmissionRepository()
        filter_dto = HistoryFilterDTO(
            date=date(2025, 1, 15),
            first_name='Alice',
            last_name='Smith'
        )

        count = repository.get_total_count(filter_dto)

        assert count == 3

    @pytest.mark.usefixtures('submissions_for_filtering')
    def test_get_unique_first_names(self):
        """Test get_unique_first_names returns sorted unique names."""
        repository = SubmissionRepository()

        names = repository.get_unique_first_names()

        assert len(names) == 3
        assert names == ['Alice', 'Bob', 'Charlie']

    @pytest.mark.usefixtures('submissions_for_filtering')
    def test_get_unique_last_names(self):
        """Test get_unique_last_names returns sorted unique names."""
        repository = SubmissionRepository()

        names = repository.get_unique_last_names()

        assert len(names) == 3
        assert names == ['Jones', 'Smith', 'Williams']

    def test_find_by_id_existing(self, sample_submission):
        """Test find_by_id returns existing submission."""
        repository = SubmissionRepository()

        result = repository.find_by_id(sample_submission.id)

        assert result is not None
        assert result.id == sample_submission.id
        assert result.first_name == sample_submission.first_name

    @pytest.mark.usefixtures('clean_database')
    def test_find_by_id_not_found(self):
        """Test find_by_id returns None for non-existent ID."""
        repository = SubmissionRepository()

        result = repository.find_by_id(99999)

        assert result is None

    def test_delete_existing(self, sample_submission):
        """Test delete removes submission from database."""
        repository = SubmissionRepository()
        initial_count = Submission.objects.count()

        result = repository.delete(sample_submission.id)

        assert result is True
        assert Submission.objects.count() == initial_count - 1
        assert repository.find_by_id(sample_submission.id) is None

    @pytest.mark.usefixtures('clean_database')
    def test_delete_not_found(self):
        """Test delete returns False for non-existent ID."""
        repository = SubmissionRepository()

        result = repository.delete(99999)

        assert result is False
