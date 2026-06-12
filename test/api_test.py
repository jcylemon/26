import requests

BASE_URL = "http://localhost:18800/api/v1"


def test_create_product():
    response = requests.post(
        f"{BASE_URL}/products",
        json={
            "name": "iPhone 16",
            "category": "electronics",
            "price": 999.99,
            "unit": "pcs",
            "quantity": 10,
        },
    )

    print("CREATE PRODUCT")
    print(response.status_code)
    print(response.json())


def test_get_products():
    response = requests.get(f"{BASE_URL}/products")

    print("GET PRODUCTS")
    print(response.status_code)
    print(response.json())


def test_buy_product():
    response = requests.post(
        f"{BASE_URL}/purchase/buy",
        params={
            "product_id": 1,
            "quantity": 2,
        },
    )

    print("BUY PRODUCT")
    print(response.status_code)
    print(response.json())


def test_statistics():
    response = requests.get(f"{BASE_URL}/statistics")

    print("STATISTICS")
    print(response.status_code)
    print(response.json())


if __name__ == "__main__":
    test_create_product()
    test_get_products()
    test_buy_product()
    test_statistics()
