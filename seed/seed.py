import requests

BASE_URL = "http://localhost:18800/api/v1/products"

data = [
    # Electronics
    {
        "name": "Laptop",
        "category": "electronics",
        "price": 1200,
        "unit": "pcs",
        "quantity": 5,
    },
    {
        "name": "Gaming Laptop",
        "category": "electronics",
        "price": 1800,
        "unit": "pcs",
        "quantity": 3,
    },
    {
        "name": "Mouse",
        "category": "electronics",
        "price": 25,
        "unit": "pcs",
        "quantity": 50,
    },
    {
        "name": "Keyboard",
        "category": "electronics",
        "price": 70,
        "unit": "pcs",
        "quantity": 30,
    },
    {
        "name": "Monitor",
        "category": "electronics",
        "price": 300,
        "unit": "pcs",
        "quantity": 20,
    },
    {
        "name": "Headphones",
        "category": "electronics",
        "price": 120,
        "unit": "pcs",
        "quantity": 25,
    },
    {
        "name": "Webcam",
        "category": "electronics",
        "price": 80,
        "unit": "pcs",
        "quantity": 15,
    },
    {
        "name": "SSD 1TB",
        "category": "electronics",
        "price": 150,
        "unit": "pcs",
        "quantity": 40,
    },
    # Food
    {
        "name": "Milk",
        "category": "food",
        "price": 1.5,
        "unit": "liter",
        "quantity": 200,
    },
    {"name": "Bread", "category": "food", "price": 2.0, "unit": "pcs", "quantity": 150},
    {
        "name": "Cheese",
        "category": "food",
        "price": 4.5,
        "unit": "pcs",
        "quantity": 100,
    },
    {"name": "Eggs", "category": "food", "price": 3.0, "unit": "box", "quantity": 120},
    {
        "name": "Chicken Breast",
        "category": "food",
        "price": 8.5,
        "unit": "kg",
        "quantity": 80,
    },
    {"name": "Rice", "category": "food", "price": 2.8, "unit": "kg", "quantity": 90},
    {"name": "Coffee", "category": "food", "price": 12, "unit": "pcs", "quantity": 60},
    # Books
    {
        "name": "Python Basics",
        "category": "books",
        "price": 30,
        "unit": "pcs",
        "quantity": 20,
    },
    {
        "name": "FastAPI Guide",
        "category": "books",
        "price": 35,
        "unit": "pcs",
        "quantity": 15,
    },
    {
        "name": "Deep Learning",
        "category": "books",
        "price": 60,
        "unit": "pcs",
        "quantity": 10,
    },
    {
        "name": "Algorithms",
        "category": "books",
        "price": 50,
        "unit": "pcs",
        "quantity": 12,
    },
    # Sports
    {
        "name": "Football",
        "category": "sports",
        "price": 20,
        "unit": "pcs",
        "quantity": 40,
    },
    {
        "name": "Basketball",
        "category": "sports",
        "price": 25,
        "unit": "pcs",
        "quantity": 30,
    },
    {
        "name": "Tennis Racket",
        "category": "sports",
        "price": 80,
        "unit": "pcs",
        "quantity": 12,
    },
    {
        "name": "Yoga Mat",
        "category": "sports",
        "price": 35,
        "unit": "pcs",
        "quantity": 18,
    },
    # Clothing
    {
        "name": "T-Shirt",
        "category": "clothing",
        "price": 15,
        "unit": "pcs",
        "quantity": 100,
    },
    {
        "name": "Jeans",
        "category": "clothing",
        "price": 50,
        "unit": "pcs",
        "quantity": 70,
    },
    {
        "name": "Jacket",
        "category": "clothing",
        "price": 120,
        "unit": "pcs",
        "quantity": 20,
    },
    {
        "name": "Sneakers",
        "category": "clothing",
        "price": 90,
        "unit": "pcs",
        "quantity": 35,
    },
    # Home
    {"name": "Chair", "category": "home", "price": 45, "unit": "pcs", "quantity": 25},
    {"name": "Desk", "category": "home", "price": 180, "unit": "pcs", "quantity": 10},
    {"name": "Lamp", "category": "home", "price": 30, "unit": "pcs", "quantity": 40},
    {"name": "Sofa", "category": "home", "price": 900, "unit": "pcs", "quantity": 4},
    # Beauty
    {
        "name": "Shampoo",
        "category": "beauty",
        "price": 8,
        "unit": "pcs",
        "quantity": 60,
    },
    {
        "name": "Perfume",
        "category": "beauty",
        "price": 90,
        "unit": "pcs",
        "quantity": 12,
    },
    {
        "name": "Face Cream",
        "category": "beauty",
        "price": 25,
        "unit": "pcs",
        "quantity": 30,
    },
    # Toys
    {
        "name": "Lego Set",
        "category": "toys",
        "price": 70,
        "unit": "pcs",
        "quantity": 20,
    },
    {"name": "Toy Car", "category": "toys", "price": 15, "unit": "pcs", "quantity": 50},
    {"name": "Puzzle", "category": "toys", "price": 12, "unit": "pcs", "quantity": 35},
    # Automotive
    {
        "name": "Motor Oil",
        "category": "automotive",
        "price": 35,
        "unit": "pcs",
        "quantity": 30,
    },
    {
        "name": "Car Battery",
        "category": "automotive",
        "price": 120,
        "unit": "pcs",
        "quantity": 10,
    },
    {
        "name": "Air Filter",
        "category": "automotive",
        "price": 18,
        "unit": "pcs",
        "quantity": 40,
    },
    # Office
    {
        "name": "Notebook",
        "category": "office",
        "price": 5,
        "unit": "pcs",
        "quantity": 200,
    },
    {"name": "Pen", "category": "office", "price": 1.5, "unit": "pcs", "quantity": 500},
    {
        "name": "Printer",
        "category": "office",
        "price": 250,
        "unit": "pcs",
        "quantity": 8,
    },
]

for item in data:
    r = requests.post(BASE_URL, json=item)
    print(r.status_code, r.json())
