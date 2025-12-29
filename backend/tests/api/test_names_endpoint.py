"""
API tests for names endpoint.

End-to-end tests with real HTTP requests and database.
"""
import pytest

from tests.factories import SubmissionFactory


@pytest.mark.api
@pytest.mark.django_db
class TestNamesEndpoint:
    """Test GET /api/names endpoint."""

    ENDPOINT = '/api/names'

    @pytest.mark.usefixtures('clean_database')
    def test_get_names_empty_database(self, api_client):
        """Test returns empty lists when no submissions exist."""
        response = api_client.get(self.ENDPOINT)

        assert response.status_code == 200
        assert response.data == {
            'first_names': [],
            'last_names': [],
        }

    @pytest.mark.usefixtures('clean_database')
    def test_get_names_returns_unique_sorted(self, api_client):
        """Test returns unique, alphabetically sorted names."""
        SubmissionFactory(first_name='Charlie', last_name='Zeta')
        SubmissionFactory(first_name='Alice', last_name='Zeta')
        SubmissionFactory(first_name='Alice', last_name='Alpha')
        SubmissionFactory(first_name='Bob', last_name='Alpha')

        response = api_client.get(self.ENDPOINT)

        assert response.status_code == 200
        assert response.data['first_names'] == ['Alice', 'Bob', 'Charlie']
        assert response.data['last_names'] == ['Alpha', 'Zeta']

    @pytest.mark.usefixtures('submissions_for_filtering')
    def test_get_names_with_submissions_for_filtering(self, api_client):
        """Test returns names from the standard filtering fixture."""
        response = api_client.get(self.ENDPOINT)

        assert response.status_code == 200
        assert 'Alice' in response.data['first_names']
        assert 'Bob' in response.data['first_names']
        assert 'Charlie' in response.data['first_names']
        assert 'Smith' in response.data['last_names']
        assert 'Jones' in response.data['last_names']
        assert 'Williams' in response.data['last_names']

    @pytest.mark.usefixtures('clean_database')
    def test_get_names_no_query_params_needed(self, api_client):
        """Test endpoint works without any query parameters (unlike /history)."""
        response = api_client.get(self.ENDPOINT)

        assert response.status_code == 200

    def test_get_names_post_not_allowed(self, api_client):
        """Test POST method is not allowed."""
        response = api_client.post(self.ENDPOINT)

        assert response.status_code == 405
