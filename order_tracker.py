"""Summarise an orders CSV: totals by customer, totals by item, grand total.

Usage:
    python3 order_tracker.py data/day-1-orders.csv

The CSV must have columns: Order, Customer, Item, Qty, Price.
"""

import csv
import sys
from collections import defaultdict


def summarise(path):
    by_customer = defaultdict(float)
    by_item = defaultdict(float)
    orders = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            total = int(row["Qty"]) * float(row["Price"])
            by_customer[row["Customer"].strip()] += total
            by_item[row["Item"].strip()] += total
            orders.append((row["Customer"].strip(), row["Item"].strip(), total))
    grand_total = sum(by_customer.values())
    largest = max(orders, key=lambda o: o[2]) if orders else None
    return {
        "by_customer": dict(sorted(by_customer.items(), key=lambda kv: -kv[1])),
        "by_item": dict(sorted(by_item.items(), key=lambda kv: -kv[1])),
        "grand_total": grand_total,
        "largest": largest,
        "order_count": len(orders),
    }


def main(path):
    s = summarise(path)
    print(f"Orders: {s['order_count']}")
    print(f"Grand total: {s['grand_total']:.2f}")
    print("\nBy customer (largest first):")
    for name, total in s["by_customer"].items():
        print(f"  {name}: {total:.2f}")
    print("\nBy item (largest first):")
    for name, total in s["by_item"].items():
        print(f"  {name}: {total:.2f}")
    if s["largest"]:
        print(f"\nLargest order: {s['largest'][0]} — {s['largest'][1]} — {s['largest'][2]:.2f}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1])
