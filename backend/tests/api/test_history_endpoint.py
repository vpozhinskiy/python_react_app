"""
API tests for history endpoint.

End-to-end tests with real HTTP requests and database.
"""
import pytest
from datetime import date, timedelta

from tests.factories import SubmissionFactory


@pytest.mark.api
@pytest.mark.django_db
class TestHistoryEndpoint:
    """Test GET /api/history endpoint."""

    ENDPOINT = '/api/history'

    @pytest.mark.usefixtures('submissions_for_filtering')
    def test_get_history_success_no_filters(self, api_client):
        """
        Test retrieving history without filters.

        Verifies:
        - Returns 200 status
        - Returns results and total
        - Results are properly formatted
        """
        params = {'date': '2025-01-15'}

        response = api_client.get(self.ENDPOINT, params)

        assert response.status_code == 200
        assert 'results' in response.data
        assert 'total' in response.data
        assert response.data['total'] == 6
        assert len(response.data['results']) <= 10

    @pytest.mark.usefixtures('submissions_for_filtering')
    def test_get_history_with_name_filters(self, api_client):
        """Test filtering by first_name and last_name."""
        params = {
            'date': '2025-01-15',
            'first_name': 'Alice',
            'last_name': 'Smith'
        }

        response = api_client.get(self.ENDPOINT, params)

        assert response.status_code == 200
        assert response.data['total'] == 3
        for result in response.data['results']:
            assert result['first_name'] == 'Alice'
            assert result['last_name'] == 'Smith'

    @pytest.mark.usefixtures('clean_database')
    def test_get_history_count_field(self, api_client):
        """
        Test count field is present and correct.

        Creates submissions with same name and verifies count.
        """
        base_date = date(2025, 1, 1)
        for i in range(3):
            SubmissionFactory(
                first_name='Alice',
                last_name='Smith',
                date=base_date + timedelta(days=i)
            )
        params = {'date': '2025-01-15'}

        response = api_client.get(self.ENDPOINT, params)

        assert response.status_code == 200
        results = response.data['results']
        latest_result = results[0]
        assert latest_result['count'] == 2

    def test_get_history_missing_required_date(self, api_client):
        """Test request fails without required date parameter."""
        response = api_client.get(self.ENDPOINT)

        assert response.status_code == 400

    def test_get_history_invalid_date_format(self, api_client):
        """Test request fails with invalid date format."""
        params = {'date': 'invalid-date'}

        response = api_client.get(self.ENDPOINT, params)

        assert response.status_code == 400

    @pytest.mark.usefixtures('clean_database')
    def test_get_history_empty_results(self, api_client):
        """Test returns empty results when no submissions match."""
        params = {'date': '2025-01-01'}

        response = api_client.get(self.ENDPOINT, params)

        assert response.status_code == 200
        assert response.data['results'] == []
        assert response.data['total'] == 0

    @pytest.mark.usefixtures('clean_database')
    def test_get_history_ordering(self, api_client):
        """Test results are ordered correctly (date DESC, names ASC)."""
        base_date = date(2025, 1, 1)
        sub3 = SubmissionFactory(first_name='Charlie', date=base_date)
        sub2 = SubmissionFactory(first_name='Bob', date=base_date + timedelta(days=1))
        sub1 = SubmissionFactory(first_name='Alice', date=base_date + timedelta(days=2))
        params = {'date': '2025-01-15'}

        response = api_client.get(self.ENDPOINT, params)

        results = response.data['results']
        assert len(results) == 3
        assert results[0]['id'] == sub1.id
        assert results[1]['id'] == sub2.id
        assert results[2]['id'] == sub3.id
