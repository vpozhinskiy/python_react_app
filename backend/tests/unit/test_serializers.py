"""
Unit tests for serializers.

Tests validation logic without database.
"""
import pytest
from datetime import date

from apps.submissions.serializers import (
    SubmissionRequestSerializer,
    HistoryRequestSerializer
)


@pytest.mark.unit
class TestSubmissionRequestSerializer:
    """Test SubmissionRequestSerializer validation."""

    def test_valid_data(self):
        """Test serializer accepts valid data."""
        data = {
            'date': '2025-05-01',
            'first_name': 'John',
            'last_name': 'Doe'
        }

        serializer = SubmissionRequestSerializer(data=data)

        assert serializer.is_valid()
        assert serializer.validated_data['date'] == date(2025, 5, 1)
        assert serializer.validated_data['first_name'] == 'John'
        assert serializer.validated_data['last_name'] == 'Doe'

    def test_missing_required_fields(self):
        """Test serializer rejects missing required fields."""
        data = {'first_name': 'John'}

        serializer = SubmissionRequestSerializer(data=data)

        assert not serializer.is_valid()
        assert 'date' in serializer.errors
        assert 'last_name' in serializer.errors

    def test_invalid_date_format(self):
        """Test serializer rejects invalid date format."""
        data = {
            'date': 'invalid-date',
            'first_name': 'John',
            'last_name': 'Doe'
        }

        serializer = SubmissionRequestSerializer(data=data)

        assert not serializer.is_valid()
        assert 'date' in serializer.errors

    def test_blank_names_rejected(self):
        """Test serializer rejects blank names."""
        data = {
            'date': '2025-05-01',
            'first_name': '',
            'last_name': ''
        }

        serializer = SubmissionRequestSerializer(data=data)

        assert not serializer.is_valid()
        assert 'first_name' in serializer.errors
        assert 'last_name' in serializer.errors

    def test_exceeds_max_length(self):
        """Test serializer rejects names exceeding max length."""
        data = {
            'date': '2025-05-01',
            'first_name': 'a' * 101,  # Max is 100
            'last_name': 'Doe'
        }

        serializer = SubmissionRequestSerializer(data=data)

        assert not serializer.is_valid()
        assert 'first_name' in serializer.errors


@pytest.mark.unit
class TestHistoryRequestSerializer:
    """Test HistoryRequestSerializer validation."""

    def test_valid_data_with_all_filters(self):
        """Test serializer accepts all filter parameters."""
        data = {
            'date': '2025-05-01',
            'first_name': 'John',
            'last_name': 'Doe'
        }

        serializer = HistoryRequestSerializer(data=data)

        assert serializer.is_valid()
        assert serializer.validated_data['date'] == date(2025, 5, 1)
        assert serializer.validated_data['first_name'] == 'John'
        assert serializer.validated_data['last_name'] == 'Doe'

    def test_valid_data_date_only(self):
        """Test serializer accepts date without optional filters."""
        data = {'date': '2025-05-01'}

        serializer = HistoryRequestSerializer(data=data)

        assert serializer.is_valid()
        assert serializer.validated_data['date'] == date(2025, 5, 1)
        assert serializer.validated_data.get('first_name') is None
        assert serializer.validated_data.get('last_name') is None

    def test_empty_string_converted_to_none(self):
        """Test empty strings in optional fields converted to None."""
        data = {
            'date': '2025-05-01',
            'first_name': '',
            'last_name': ''
        }

        serializer = HistoryRequestSerializer(data=data)

        assert serializer.is_valid()
        assert serializer.validated_data.get('first_name') is None
        assert serializer.validated_data.get('last_name') is None

    def test_missing_required_date(self):
        """Test serializer rejects missing date."""
        data = {'first_name': 'John'}

        serializer = HistoryRequestSerializer(data=data)

        assert not serializer.is_valid()
        assert 'date' in serializer.errors
