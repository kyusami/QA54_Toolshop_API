import pytest
import requests

from config import API_BASE_URL


@pytest.fixture(scope="session")
def base_url():
    return API_BASE_URL


@pytest.fixture
def api_session():
    with requests.Session() as session:
        yield session
