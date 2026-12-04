# VA Toolkit — data-entry practice tools

A small **learning/practice project**: two Python tools and one JavaScript tool for the kind of data-entry work a virtual assistant does every day — cleaning an orders CSV and totalling it up.

I built this while learning Python and JavaScript, as part of my plan to start earning as a virtual assistant / data-entry freelancer. The sample data is my real Day 1 Google Sheets practice file (10 orders), and the answers are checked in the tests.

## Tools

| Tool | What it does |
| --- | --- |
| `csv_cleaner.py` | Cleans an orders CSV: tidies customer names, validates qty and price, adds a `Total` column. Bad rows are listed and skipped, never silently fixed. |
| `order_tracker.py` | Summarises an orders CSV: grand total, totals by customer, totals by item, and the largest order. |
| `totals.js` | The same summary as `order_tracker.py`, in JavaScript (Node, no dependencies). |

## How to run it

Python 3, no extra packages needed.

```bash
python3 csv_cleaner.py data/day-1-orders.csv cleaned.csv
python3 order_tracker.py data/day-1-orders.csv
node totals.js data/day-1-orders.csv
```

Expected output for the sample file: 10 orders, grand total **104.50**, largest order **Arif — Pen pack — 20**.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

All 4 tests pass, and they check the real answers from the Day 1 practice sheet.

## Sample data

`data/day-1-orders.csv` — the 10 practice orders from my Day 1 Sheets practice (customers Ayesha, Rahim, Sara, Tanvir, Nila, Arif, Mina, Kabir, Lina, Hossain). Practice data only, not real customers.

## What I learned

- Reading and writing CSVs in Python, and handling bad rows properly.
- The same logic in JavaScript with Node.
- Writing tests that check real expected answers, not just that the code runs.

## Find me

- Portfolio: https://fardin6490.github.io/sm_fardin/
- GitHub: https://github.com/Fardin6490
