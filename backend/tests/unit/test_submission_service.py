"""
Unit tests for SubmissionService.

Tests business logic in isolation with mocked repository.
"""
import pytest
from unittest.mock import Mock
from datetime import date

from apps.submissions.services import SubmissionService
from apps.submissions.dto import SubmissionDTO
from apps.submissions.models import Submission


@pytest.mark.unit
class TestSubmissionService:
    """Test suite for SubmissionService business logic."""

    def test_submit_success_valid_data(
        self,
        mock_submission_repository,
        valid_submission_dto,
        mock_time_sleep,
        mock_random_uniform
    ):
        """
        Test successful submission with valid data.

        Verifies:
        - Validation passes
        - Random delay is simulated
        - Repository save is called
        - Returns success response
        """
        service = SubmissionService(mock_submission_repository)
        mock_submission = Mock(spec=Submission, id=1)
        mock_submission_repository.save.return_value = mock_submission

        result = service.submit(valid_submission_dto)

        assert result['success'] is True
        assert 'error' not in result
        mock_random_uniform.assert_called_once_with(0, 3)
        mock_time_sleep.assert_called_once_with(0.5)
        mock_submission_repository.save.assert_called_once_with(valid_submission_dto)

    def test_submit_failure_whitespace_in_first_name(
        self,
        mock_submission_repository,
    ):
        """
        Test submission fails when first_name contains whitespace.

        Verifies:
        - Validation catches whitespace
        - Error message is correct
        - Repository is NOT called
        """
        service = SubmissionService(mock_submission_repository)
        dto = SubmissionDTO(
            first_name='John Smith',
            last_name='Doe',
            date=date(2025, 5, 1)
        )

        result = service.submit(dto)

        assert result['success'] is False
        assert 'error' in result
        assert 'first_name' in result['error']
        assert result['error']['first_name'] == ["No whitespace in first name is allowed"]
        mock_submission_repository.save.assert_not_called()

    def test_submit_failure_whitespace_in_last_name(
        self,
        mock_submission_repository,
    ):
        """Test submission fails when last_name contains whitespace."""
        service = SubmissionService(mock_submission_repository)
        dto = SubmissionDTO(
            first_name='John',
            last_name='Doe Junior',
            date=date(2025, 5, 1)
        )

        result = service.submit(dto)

        assert result['success'] is False
        assert 'last_name' in result['error']
        assert result['error']['last_name'] == ["No whitespace in last name is allowed"]

    def test_submit_failure_whitespace_in_both_names(
        self,
        mock_submission_repository
    ):
        """Test submission fails with whitespace in both names."""
        service = SubmissionService(mock_submission_repository)
        dto = SubmissionDTO(
            first_name='John Smith',
            last_name='Doe Junior',
            date=date(2025, 5, 1)
        )

        result = service.submit(dto)

        assert result['success'] is False
        assert 'first_name' in result['error']
        assert 'last_name' in result['error']

    def test_validate_empty_dict_for_valid_data(
        self,
        mock_submission_repository,
        valid_submission_dto
    ):
        """Test _validate returns empty dict for valid data."""
        service = SubmissionService(mock_submission_repository)

        errors = service._validate(valid_submission_dto)

        assert errors == {}

    def test_validate_returns_errors_for_invalid_data(
        self,
        mock_submission_repository
    ):
        """Test _validate returns error dict for invalid data."""
        service = SubmissionService(mock_submission_repository)
        dto = SubmissionDTO(
            first_name='John Smith',
            last_name='Doe',
            date=date(2025, 5, 1)
        )

        errors = service._validate(dto)

        assert 'first_name' in errors
        assert errors['first_name'] == ["No whitespace in first name is allowed"]
