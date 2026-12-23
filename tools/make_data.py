"""Rebuild the synthetic class datasets with Python alone."""
import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
CITIES = ["Dhaka", "Khulna", "Sylhet", "Rajshahi", "Chattogram"]
ITEMS = [
    ("P01", "Notebook", "Paper", 80),
    ("P02", "Pen", "Writing", 15),
    ("P03", "Sketchbook", "Paper", 150),
    ("P04", "Pencil", "Writing", 10),
    ("P05", "Ruler", "Tools", 35),
    ("P06", "Marker", "Writing", 55),
    ("P07", "Folder", "Paper", 45),
    ("P08", "Scissors", "Tools", 120),
    ("P09", "Glue", "Tools", 60),  # only in the catalog
]


def write(name, header, rows):
    path = DATA / name
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header.split())
        writer.writerows(rows)
    print("Wrote", path)


def small_data():
    rng = random.Random(42)
    write("products.csv", "product_id product category unit_price", ITEMS)
    people = [(f"{i:04}", rng.choice(CITIES), rng.choice(["Student", "Office", "Home"]))
              for i in range(1, 101)]
    write("customers.csv", "customer_id city segment", people)
    orders = []
    for i in range(1200):
        day = date(2025, 1, 1) + timedelta(days=i * 180 // 1200)
        cust = rng.choice(people)[0]
        item = rng.choice(ITEMS[:8])
        qty = rng.randint(1, 6)
        channel = rng.choice(["Web", "Store"])
        status = rng.choices(["Paid", "Cancelled", "Returned"], [85, 10, 5])[0]
        orders.append([f"O{i+1:04}", day, cust, item[0], qty, item[3], channel, status])
    write("orders.csv", "order_id date customer_id product_id qty unit_price channel status", orders)
    messy = [
        ("A01", " dhaka ", "2", "BDT 80", "2025-01-01", "Paid"),
        ("A01", " dhaka ", "2", "BDT 80", "2025-01-01", "Paid"),
        ("A02", "SYLHET", "1", "BDT 15", "2025-01-02", "paid "),
        ("A03", "", "3", "BDT 35", "2025-01-02", "PAID"),
        ("A04", "Khulna", "two", "BDT 55", "2025-01-04", "Paid"),
        ("A05", "Dhaka", "2", "?", "2025-01-05", "Paid"),
        ("A06", "Dhaka", "-1", "BDT 120", "2025-01-06", "Paid"),
        ("A07", "sylhet", "1", "BDT 1,200", "2025-01-07", "Paid"),
        ("A08", "dhaka", "2", "BDT 45", "2025-02-30", "Paid"),
        ("A09", "Khulna", "2", "BDT 10", "2025-01-09", "Cancelled"),
        ("A10", "Rajshahi", "1", "BDT 150", "2025-01-10", "Paid"),
        ("A11", "Dhaka", "", "BDT 15", "2025-01-11", "Paid"),
    ]
    write("messy.csv", "order_id city qty price date status", messy)
    loans = []
    for i in range(180):
        branch = rng.choice(["Central", "East", "West"])
        start = date(2025, 3, 1) + timedelta(days=rng.randrange(45))
        end = start + timedelta(days=rng.randrange(1, 16)) if i % 8 else ""
        loans.append([f"L{i+1:03}", branch, rng.choice(["Fiction", "History", "Science"]), start, end])
    write("loans.csv", "loan_id branch genre checkout returned", loans + loans[:2])


def event_rows(n):
    rng = random.Random(93)
    days = [(date(2025, 1, 1) + timedelta(days=i)).isoformat() for i in range(365)]
    for i in range(1, n + 1):
        day = rng.choice(days)
        city = rng.choice(CITIES)
        product, _, _, price = rng.choice(ITEMS[:8])
        qty = rng.randint(1, 12)
        status = "Paid" if rng.random() < 0.87 else "Cancelled"
        yield i, day, city, product, qty, price, status


def make_large(rows):
    name = f"large/sales_{rows}.csv"
    write(name, "sale_id date city product_id qty unit_price status", event_rows(rows))
    return DATA / name


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=int, help="Build just a sales file of this many rows")
    args = parser.parse_args()
    if args.rows is None:
        small_data()
        make_large(12_003)
    elif args.rows > 0:
        make_large(args.rows)
    else:
        parser.error("Choose a positive row count.")
