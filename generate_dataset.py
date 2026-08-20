"""
generate_dataset.py

Generates a synthetic, already-cleaned retail transactions dataset
(structurally consistent with the Week 2 cleaning pipeline output) sized
and shaped for meaningful visualization: a full year of daily transactions
across multiple countries and products, with a modest number of outliers
and cancellations retained (as flags) so the charts have something
realistic to show.

Usage:
    python src/generate_dataset.py --out data/cleaned_sales.csv --rows 6000
"""

import argparse
import random
from datetime import datetime, timedelta

import numpy as np
import pandas as pd

RNG = np.random.default_rng(7)
random.seed(7)

PRODUCTS = [
    ("85123A", "White Hanging Heart T-Light Holder", 2.95),
    ("71053", "White Metal Lantern", 3.75),
    ("84406B", "Cream Cupid Hearts Coat Hanger", 4.25),
    ("21730", "Glass Star Frosted T-Light Holder", 4.95),
    ("22752", "Set 7 Babushka Nesting Boxes", 9.95),
    ("84029E", "Red Woolly Hottie White Heart", 5.45),
    ("84029G", "Knitted Union Flag Hot Water Bottle", 6.75),
    ("22633", "Hand Warmer Union Jack", 2.10),
    ("22632", "Hand Warmer Red Polka Dot", 2.10),
    ("21931", "Jumbo Storage Bag Suki", 3.25),
    ("47566", "Party Bunting", 8.50),
    ("22423", "Regency Cakestand 3 Tier", 12.75),
]

COUNTRIES = {
    "United Kingdom": 0.62,
    "Germany": 0.10,
    "France": 0.09,
    "Spain": 0.06,
    "United States": 0.07,
    "Netherlands": 0.04,
    "Ireland": 0.02,
}

START = datetime(2025, 1, 1)
END = datetime(2025, 12, 31)


def seasonal_multiplier(dt: datetime) -> float:
    """Simple seasonal demand curve: a Q4/holiday lift and a summer dip."""
    month = dt.month
    if month in (11, 12):
        return 1.75
    if month in (6, 7, 8):
        return 0.78
    if month == 1:
        return 0.75
    if month in (3, 4):
        return 1.05
    return 0.95


def weekday_multiplier(dt: datetime) -> float:
    """Weekday shopping pattern: quieter on weekends for this B2B-leaning mix."""
    wd = dt.weekday()  # 0=Mon
    return {0: 1.05, 1: 1.1, 2: 1.1, 3: 1.05, 4: 0.95, 5: 0.55, 6: 0.5}[wd]


def random_date_in_range() -> datetime:
    total_days = (END - START).days
    d = START + timedelta(days=random.randint(0, total_days))
    hour = random.randint(8, 20)
    minute = random.randint(0, 59)
    return d.replace(hour=hour, minute=minute)


def make_row(invoice_id: int, customer_ids: list) -> dict:
    dt = random_date_in_range()
    seasonal = seasonal_multiplier(dt)
    weekday = weekday_multiplier(dt)
    demand_factor = seasonal * weekday

    country = random.choices(list(COUNTRIES.keys()), weights=list(COUNTRIES.values()))[0]
    stock_code, description, base_price = random.choice(PRODUCTS)

    base_qty = max(1, int(round(RNG.poisson(9) * demand_factor)))
    quantity = base_qty

    # ~2.5% chance this line is a cancelled/returned order (negative qty)
    is_cancelled = random.random() < 0.025
    invoice_no = str(536000 + invoice_id)
    if is_cancelled:
        invoice_no = "C" + invoice_no
        quantity = -abs(quantity)

    # ~1.5% chance of a bulk/wholesale outlier order
    is_outlier = False
    if not is_cancelled and random.random() < 0.015:
        quantity = random.randint(150, 400)
        is_outlier = True

    unit_price = round(base_price * random.uniform(0.92, 1.08), 2)

    return {
        "InvoiceNo": invoice_no,
        "StockCode": stock_code,
        "Description": description,
        "Quantity": quantity,
        "InvoiceDate": dt,
        "UnitPrice": unit_price,
        "Customer ID": random.choice(customer_ids),
        "Country": country,
        "is_cancelled": is_cancelled,
        "is_outlier_qty": is_outlier,
    }


def main():
    parser = argparse.ArgumentParser(description="Generate a synthetic cleaned sales dataset for visualization.")
    parser.add_argument("--out", default="data/cleaned_sales.csv")
    parser.add_argument("--rows", type=int, default=6000)
    args = parser.parse_args()

    customer_ids = [f"C{10000 + i}" for i in range(400)]
    rows = [make_row(i, customer_ids) for i in range(args.rows)]
    df = pd.DataFrame(rows)

    df["OrderValue"] = df["Quantity"] * df["UnitPrice"]
    df["OrderMonth"] = df["InvoiceDate"].dt.to_period("M").astype(str)
    df["DayOfWeek"] = df["InvoiceDate"].dt.day_name()

    import os
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    df.to_csv(args.out, index=False)
    print(f"Wrote {len(df)} rows to {args.out}")


if __name__ == "__main__":
    main()
