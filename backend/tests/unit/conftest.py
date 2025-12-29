"""Fixtures specific to unit tests."""
import pytest
from unittest.mock import patch
from datetime import date

from tests.factories import SubmissionDTOFactory


@pytest.fixture
def valid_submission_dto():
    """Valid SubmissionDTO for testing."""
    return SubmissionDTOFactory(
        first_name='John',
        last_name='Doe',
        date=date(2025, 5, 1)
    )


@pytest.fixture
def invalid_submission_dto_whitespace():
    """SubmissionDTO with whitespace in names (invalid)."""
    return SubmissionDTOFactory(
        first_name='John Smith',  # Has whitespace
        last_name='Doe Junior'    # Has whitespace
    )


@pytest.fixture
def mock_time_sleep():
    """Mock time.sleep to avoid delays in tests."""
    with patch('time.sleep') as mock_sleep:
        yield mock_sleep


@pytest.fixture
def mock_random_uniform():
    """Mock random.uniform for predictable delay values."""
    with patch('random.uniform') as mock_uniform:
        mock_uniform.return_value = 0.5
        yield mock_uniform
