import logging

import pytest
import requests

from config import API_BASE_URL, TIMEOUT


logger = logging.getLogger(__name__)


def log_response(response, *args, **kwargs):
    logger.info(
        "%s %s | Status code: %s",
        response.request.method,
        response.request.path_url,
        response.status_code
    )


@pytest.fixture(scope="session")
def base_url():
    return API_BASE_URL


@pytest.fixture
def api_session():
    with requests.Session() as session:
        session.hooks["response"].append(log_response)
        yield session


@pytest.fixture
def first_product(base_url, api_session):
    response = api_session.get(
        f"{base_url}/products",
        timeout=TIMEOUT
    )

    assert response.status_code == 200

    products = response.json()["data"]
    assert products

    return products[0]