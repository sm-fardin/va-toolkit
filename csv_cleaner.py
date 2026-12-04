"""Clean an orders CSV: tidy names, validate numbers, add line totals.

Usage:
    python3 csv_cleaner.py data/day-1-orders.csv cleaned.csv

The input must have columns: Order, Customer, Item, Qty, Price.
The output has the same columns plus Total, and a summary printed at the end.
Rows with a bad quantity or price are skipped and listed, never silently fixed.
"""

import csv
import sys


def clean_row(row):
    """Return a cleaned row dict, or (None, reason) if the row is unusable."""
    customer = (row.get("Customer") or "").strip().title()
    item = (row.get("Item") or "").strip()
    if not customer or not item:
        return None, "missing customer or item"
    try:
        qty = int(row["Qty"])
        price = float(row["Price"])
    except (KeyError, TypeError, ValueError):
        return None, "qty or price is not a number"
    if qty <= 0 or price < 0:
        return None, "qty must be above 0 and price must not be negative"
    return {
        "Order": (row.get("Order") or "").strip(),
        "Customer": customer,
        "Item": item,
        "Qty": qty,
        "Price": f"{price:.2f}",
        "Total": f"{qty * price:.2f}",
    }, None


def clean_file(input_path, output_path):
    cleaned, skipped = [], []
    with open(input_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            clean, reason = clean_row(row)
            if clean is None:
                skipped.append((row, reason))
            else:
                cleaned.append(clean)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["Order", "Customer", "Item", "Qty", "Price", "Total"]
        )
        writer.writeheader()
        writer.writerows(cleaned)
    grand_total = sum(float(r["Total"]) for r in cleaned)
    print(f"Kept {len(cleaned)} rows, skipped {len(skipped)} rows.")
    for row, reason in skipped:
        print(f"  Skipped {row}: {reason}")
    print(f"Grand total: {grand_total:.2f}")
    return cleaned, skipped


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    clean_file(sys.argv[1], sys.argv[2])
