import csv
import random
from datetime import datetime, timedelta

random.seed(42)

# --- Products ---
categories = {
    "Electronics": ["Wireless Earbuds", "Smartphone Case", "Bluetooth Speaker", "Power Bank", "USB Cable", "Laptop Stand", "Webcam", "Smartwatch"],
    "Clothing": ["Cotton T-Shirt", "Denim Jeans", "Formal Shirt", "Hoodie", "Kurta", "Saree", "Jacket", "Sneakers"],
    "Home & Kitchen": ["Non-Stick Pan", "Steel Water Bottle", "Mixer Grinder", "Table Lamp", "Storage Box", "Cushion Cover", "Wall Clock"],
    "Beauty": ["Face Wash", "Moisturizer", "Lipstick", "Hair Oil", "Sunscreen", "Perfume"],
    "Sports": ["Yoga Mat", "Cricket Bat", "Football", "Dumbbell Set", "Running Shoes"],
    "Books": ["Fiction Novel", "Self-Help Book", "Cookbook", "Children's Storybook", "Biography"]
}

products = []
pid = 1
for category, items in categories.items():
    for item in items:
        price = round(random.uniform(150, 5000), 2)
        products.append({"product_id": pid, "product_name": item, "category": category, "unit_price": price})
        pid += 1

with open("../raw_data/products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["product_id", "product_name", "category", "unit_price"])
    writer.writeheader()
    writer.writerows(products)

print(f"Generated {len(products)} products")

# --- Customers ---
cities = [
    ("Mumbai", "Maharashtra"), ("Delhi", "Delhi"), ("Bangalore", "Karnataka"),
    ("Hyderabad", "Telangana"), ("Chennai", "Tamil Nadu"), ("Pune", "Maharashtra"),
    ("Kolkata", "West Bengal"), ("Ahmedabad", "Gujarat"), ("Jaipur", "Rajasthan"),
    ("Lucknow", "Uttar Pradesh")
]
first_names = ["Aarav","Vivaan","Aditya","Vihaan","Arjun","Sai","Reyansh","Krishna","Ishaan","Rohan",
               "Ananya","Diya","Saanvi","Aadhya","Myra","Pari","Anika","Navya","Riya","Ishita"]
last_names = ["Sharma","Verma","Patel","Reddy","Gupta","Nair","Iyer","Singh","Rao","Mehta"]

customers = []
for cid in range(1, 401):
    city, state = random.choice(cities)
    name = f"{random.choice(first_names)} {random.choice(last_names)}"
    customers.append({"customer_id": cid, "customer_name": name, "city": city, "state": state})

with open("../raw_data/customers.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["customer_id", "customer_name", "city", "state"])
    writer.writeheader()
    writer.writerows(customers)

print(f"Generated {len(customers)} customers")

# --- Orders ---
start_date = datetime(2024, 1, 1)
end_date = datetime(2025, 12, 31)
total_days = (end_date - start_date).days

orders = []
for oid in range(1, 6001):
    customer_id = random.randint(1, 400)
    product = random.choice(products)
    order_date = start_date + timedelta(days=random.randint(0, total_days))
    quantity = random.randint(1, 5)
    discount_pct = random.choice([0, 0, 0, 5, 10, 15])
    total_amount = round(product["unit_price"] * quantity * (1 - discount_pct / 100), 2)
    orders.append({
        "order_id": oid,
        "customer_id": customer_id,
        "product_id": product["product_id"],
        "order_date": order_date.strftime("%Y-%m-%d"),
        "quantity": quantity,
        "discount_pct": discount_pct,
        "total_amount": total_amount
    })

with open("../raw_data/orders.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["order_id", "customer_id", "product_id", "order_date", "quantity", "discount_pct", "total_amount"])
    writer.writeheader()
    writer.writerows(orders)

print(f"Generated {len(orders)} orders")
print("\nDone! Check the raw_data folder for 3 CSV files.")