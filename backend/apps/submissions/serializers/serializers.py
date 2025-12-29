"""
Serializers for request validation and response formatting.

Serializers handle:
- Input validation (types, required fields, formats)
- Output serialization (DTOs -> JSON)
- Error message formatting

Uses Django REST Framework serializers.
"""
from rest_framework import serializers


class SubmissionRequestSerializer(serializers.Serializer):
    """
    Validates submission form data from POST request.

    Expected JSON:
    {
        "date": "2025-05-01",
        "first_name": "John",
        "last_name": "Doe"
    }
    """
    date = serializers.DateField(
        required=True,
        help_text="Submission date in YYYY-MM-DD format"
    )
    first_name = serializers.CharField(
        max_length=100,
        required=True,
        allow_blank=False,
        help_text="User's first name"
    )
    last_name = serializers.CharField(
        max_length=100,
        required=True,
        allow_blank=False,
        help_text="User's last name"
    )


class HistoryRequestSerializer(serializers.Serializer):
    """
    Validates query parameters for history filtering.

    Expected query params:
    ?date=2025-05-01&first_name=John&last_name=Doe

    - date is required
    - first_name and last_name are optional
    """
    date = serializers.DateField(
        required=True,
        help_text="Filter submissions with date <= this value"
    )
    first_name = serializers.CharField(
        max_length=100,
        required=False,
        allow_null=True,
        allow_blank=True,
        help_text="Filter by first name (optional)"
    )
    last_name = serializers.CharField(
        max_length=100,
        required=False,
        allow_null=True,
        allow_blank=True,
        help_text="Filter by last name (optional)"
    )

    def validate_first_name(self, value):
        """Convert empty string to None for optional filter."""
        return value if value else None

    def validate_last_name(self, value):
        """Convert empty string to None for optional filter."""
        return value if value else None


class HistoryItemSerializer(serializers.Serializer):
    """
    Serializes a single history item for response.

    Converts HistoryItemDTO to JSON format:
    {
        "id": 1,
        "date": "2025-05-01",
        "first_name": "John",
        "last_name": "Doe",
        "count": 5
    }
    """
    id = serializers.IntegerField(
        help_text="Submission ID"
    )
    date = serializers.DateField(
        help_text="Submission date"
    )
    first_name = serializers.CharField(
        help_text="User's first name"
    )
    last_name = serializers.CharField(
        help_text="User's last name"
    )
    count = serializers.IntegerField(
        help_text="Number of submissions with same name and earlier date"
    )
