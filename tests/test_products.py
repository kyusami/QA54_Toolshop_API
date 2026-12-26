import pytest

from config import TIMEOUT


pytestmark = pytest.mark.products


@pytest.mark.positive
def test_get_products(base_url, api_session):
    response = api_session.get(
        f"{base_url}/products",
        params={"page": 1},
        timeout=TIMEOUT
    )

    assert response.status_code == 200

    body = response.json()

    assert body["current_page"] == 1
    assert isinstance(body["data"], list)
    assert body["data"]

    for product in body["data"]:
        assert product["id"]
        assert product["name"].strip()


@pytest.mark.positive
def test_get_product_by_id(base_url, api_session, first_product):
    product_id = first_product["id"]

    response = api_session.get(
        f"{base_url}/products/{product_id}",
        timeout=TIMEOUT
    )

    assert response.status_code == 200

    actual = response.json()

    assert actual["id"] == product_id
    assert actual["name"] == first_product["name"]


@pytest.mark.negative
def test_get_missing_product(base_url, api_session):
    missing_id = "0" * 26

    response = api_session.get(
        f"{base_url}/products/{missing_id}",
        timeout=TIMEOUT
    )

    assert response.status_code == 404
    assert "not found" in response.json()["message"].lower()


@pytest.mark.positive
def test_search_product(base_url, api_session):
    query = "pliers"

    response = api_session.get(
        f"{base_url}/products/search",
        params={"q": query},
        timeout=TIMEOUT
    )

    assert response.status_code == 200

    products = response.json()["data"]

    assert products

    names = [product["name"].lower() for product in products]

    assert all(query in name for name in names)


@pytest.mark.positive
def test_filter_products_by_brand(base_url, api_session, first_product):
    brand_id = first_product["brand"]["id"]

    response = api_session.get(
        f"{base_url}/products",
        params={"by_brand": brand_id},
        timeout=TIMEOUT
    )

    assert response.status_code == 200

    filtered_products = response.json()["data"]

    assert filtered_products

    for product in filtered_products:
        assert product["brand"]["id"] == brand_id


@pytest.mark.negative
@pytest.mark.parametrize(
    "endpoint, params",
    [
        pytest.param(
            "/products/search",
            {"q": "xyznonexistent123456"},
            id="nonexistent_product"
        ),
        pytest.param(
            "/products",
            {"by_brand": "0" * 26},
            id="nonexistent_brand"
        )
    ]
)
def test_empty_products(base_url, api_session, endpoint, params):
    response = api_session.get(
        f"{base_url}{endpoint}",
        params=params,
        timeout=TIMEOUT
    )

    assert response.status_code == 200

    body = response.json()

    assert body["data"] == []
    assert body["total"] == 0