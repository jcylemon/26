import requests

BASE_URL = "http://localhost:18800/api/v1/products"

data = [
    {
        "name": "Laptop",
        "category": "electronics",
        "price": 1200,
        "unit": "pcs",
        "quantity": 2,
    },
    {
        "name": "Mouse",
        "category": "electronics",
        "price": 25,
        "unit": "pcs",
        "quantity": 10,
    },
    {"name": "Milk", "category": "food", "price": 1.5, "unit": "liter", "quantity": 20},
    {"name": "Bread", "category": "food", "price": 2.0, "unit": "pcs", "quantity": 15},
    {
        "name": "Monitor",
        "category": "electronics",
        "price": 300,
        "unit": "pcs",
        "quantity": 3,
    },
]

for item in data:
    r = requests.post(BASE_URL, json=item)
    print(r.status_code, r.json())
