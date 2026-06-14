import random
import requests

BASE_URL = "http://localhost:18800/api/v1"

PURCHASES_COUNT = 200

hot_products = [1, 2, 3, 4, 5]
medium_products = list(range(6, 21))
low_products = list(range(21, 41))

for i in range(PURCHASES_COUNT):
    roll = random.random()

    if roll < 0.6:
        product_id = random.choice(hot_products)

    elif roll < 0.9:
        product_id = random.choice(medium_products)

    else:
        product_id = random.choice(low_products)

    quantity = random.randint(1, 5)

    requests.post(
        f"{BASE_URL}/purchase/buy",
        params={
            "product_id": product_id,
            "quantity": quantity,
        },
    )

    print(f"[{i + 1}] " f"product={product_id} " f"qty={quantity}")
