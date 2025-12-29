"""Fixtures specific to API tests."""
import pytest


@pytest.fixture
def authenticated_client(api_client):
    """
    Authenticated API client (if authentication is added later).
    Currently returns regular client.
    """
    return api_client
