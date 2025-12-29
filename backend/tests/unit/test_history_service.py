"""
Unit tests for HistoryService.

Tests service orchestration with mocked repository.
"""
import pytest
from datetime import date

from apps.submissions.services import HistoryService
from apps.submissions.dto import HistoryFilterDTO, HistoryItemDTO


@pytest.mark.unit
class TestHistoryService:
    """Test suite for HistoryService."""

    def test_get_history_returns_results_and_total(
        self,
        mock_submission_repository
    ):
        """
        Test get_history returns filtered results with total count.

        Verifies:
        - Calls repository methods with correct parameters
        - Returns structured response with results and total
        """
        service = HistoryService(mock_submission_repository)
        filter_dto = HistoryFilterDTO(
            date=date(2025, 5, 1),
            first_name='John',
            last_name='Doe'
        )
        mock_results = [
            HistoryItemDTO(
                id=1,
                date=date(2025, 5, 1),
                first_name='John',
                last_name='Doe',
                count=3
            ),
            HistoryItemDTO(
                id=2,
                date=date(2025, 4, 30),
                first_name='John',
                last_name='Doe',
                count=2
            )
        ]
        mock_submission_repository.get_filtered_history.return_value = mock_results
        mock_submission_repository.get_total_count.return_value = 15

        result = service.get_history(filter_dto, limit=10)

        assert result['results'] == mock_results
        assert result['total'] == 15
        mock_submission_repository.get_filtered_history.assert_called_once_with(
            filter_dto,
            10
        )
        mock_submission_repository.get_total_count.assert_called_once_with(filter_dto)

    def test_get_history_uses_default_limit(
        self,
        mock_submission_repository
    ):
        """Test get_history uses default limit of 10."""
        service = HistoryService(mock_submission_repository)
        filter_dto = HistoryFilterDTO(date=date(2025, 5, 1))
        mock_submission_repository.get_filtered_history.return_value = []
        mock_submission_repository.get_total_count.return_value = 0

        service.get_history(filter_dto)

        mock_submission_repository.get_filtered_history.assert_called_once_with(
            filter_dto,
            10
        )

    def test_get_filter_options_returns_unique_names(
        self,
        mock_submission_repository
    ):
        """
        Test get_filter_options returns unique first and last names.

        Verifies:
        - Calls repository methods
        - Returns structured dict with both name lists
        """
        service = HistoryService(mock_submission_repository)
        mock_first_names = ['Alice', 'Bob', 'Charlie']
        mock_last_names = ['Smith', 'Jones', 'Williams']
        mock_submission_repository.get_unique_first_names.return_value = mock_first_names
        mock_submission_repository.get_unique_last_names.return_value = mock_last_names

        result = service.get_filter_options()

        assert result['first_names'] == mock_first_names
        assert result['last_names'] == mock_last_names
        mock_submission_repository.get_unique_first_names.assert_called_once()
        mock_submission_repository.get_unique_last_names.assert_called_once()
