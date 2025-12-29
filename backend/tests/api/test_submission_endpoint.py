"""
API tests for submission endpoint.

End-to-end tests with real HTTP requests and database.
"""
import pytest
from datetime import date
from unittest.mock import patch

from apps.submissions.models import Submission


@pytest.mark.api
@pytest.mark.django_db
class TestSubmissionEndpoint:
    """Test POST /api/submit endpoint."""

    ENDPOINT = '/api/submit'

    @pytest.mark.usefixtures('clean_database')
    @patch('apps.submissions.services.submission_service.time.sleep')
    @patch('apps.submissions.services.submission_service.random.uniform', return_value=0.5)
    def test_submit_success(self, mock_uniform, mock_sleep, api_client):
        """
        Test successful submission.

        Verifies:
        - Returns 200 status
        - Returns success response
        - Creates submission in database
        """
        data = {
            'date': '2025-05-01',
            'first_name': 'John',
            'last_name': 'Doe'
        }

        response = api_client.post(self.ENDPOINT, data, format='json')

        assert response.status_code == 200
        assert response.data['success'] is True
        assert Submission.objects.count() == 1
        submission = Submission.objects.first()
        assert submission.first_name == 'John'
        assert submission.last_name == 'Doe'
        assert submission.date == date(2025, 5, 1)

    @pytest.mark.usefixtures('clean_database')
    def test_submit_validation_error_whitespace(self, api_client):
        """
        Test submission fails with whitespace in names.

        Verifies:
        - Returns 400 status
        - Returns error response
        - Does NOT create submission in database
        """
        data = {
            'date': '2025-05-01',
            'first_name': 'John Smith',
            'last_name': 'Doe'
        }

        response = api_client.post(self.ENDPOINT, data, format='json')

        assert response.status_code == 400
        assert response.data['success'] is False
        assert 'error' in response.data
        assert 'first_name' in response.data['error']
        assert Submission.objects.count() == 0

    def test_submit_serializer_validation_error(self, api_client):
        """
        Test submission fails with invalid data format.

        Verifies:
        - Returns 400 status
        - Returns serializer errors
        """
        data = {
            'date': 'invalid-date',
            'first_name': 'John',
            'last_name': 'Doe'
        }

        response = api_client.post(self.ENDPOINT, data, format='json')

        assert response.status_code == 400
        assert 'error' in response.data

    def test_submit_missing_required_fields(self, api_client):
        """Test submission fails with missing required fields."""
        data = {'first_name': 'John'}

        response = api_client.post(self.ENDPOINT, data, format='json')

        assert response.status_code == 400

    def test_submit_empty_names(self, api_client):
        """Test submission fails with empty names."""
        data = {
            'date': '2025-05-01',
            'first_name': '',
            'last_name': ''
        }

        response = api_client.post(self.ENDPOINT, data, format='json')

        assert response.status_code == 400

    @patch('apps.submissions.services.submission_service.time.sleep')
    @patch('apps.submissions.services.submission_service.random.uniform', return_value=2.5)
    def test_submit_delay_simulation(self, mock_uniform, mock_sleep, api_client):
        """
        Test that delay is simulated (mocked in tests).

        Verifies random.uniform and time.sleep are called.
        """
        data = {
            'date': '2025-05-01',
            'first_name': 'John',
            'last_name': 'Doe'
        }

        response = api_client.post(self.ENDPOINT, data, format='json')

        assert response.status_code == 200
        mock_uniform.assert_called_once_with(0, 3)
        mock_sleep.assert_called_once_with(2.5)
