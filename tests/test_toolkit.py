import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from csv_cleaner import clean_row, clean_file
from order_tracker import summarise

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "day-1-orders.csv")


class TestCleaner(unittest.TestCase):
    def test_clean_row_adds_total(self):
        row, reason = clean_row(
            {"Order": "1", "Customer": "  ayesha ", "Item": "Notebook", "Qty": "2", "Price": "3.50"}
        )
        self.assertIsNone(reason)
        self.assertEqual(row["Customer"], "Ayesha")
        self.assertEqual(row["Total"], "7.00")

    def test_bad_qty_is_skipped(self):
        row, reason = clean_row(
            {"Order": "2", "Customer": "Rahim", "Item": "Pen pack", "Qty": "five", "Price": "2.00"}
        )
        self.assertIsNone(row)
        self.assertIn("not a number", reason)

    def test_day1_file_totals(self):
        cleaned, skipped = clean_file(DATA, "/tmp/cleaned-test.csv")
        self.assertEqual(len(cleaned), 10)
        self.assertEqual(len(skipped), 0)
        totals = [r["Total"] for r in cleaned]
        self.assertEqual(
            totals, ["7.00", "10.00", "12.00", "14.00", "8.00", "20.00", "8.00", "3.50", "16.00", "6.00"]
        )


class TestTracker(unittest.TestCase):
    def test_day1_summary(self):
        s = summarise(DATA)
        self.assertEqual(s["order_count"], 10)
        self.assertAlmostEqual(s["grand_total"], 104.50)
        self.assertEqual(s["largest"], ("Arif", "Pen pack", 20.0))
        self.assertAlmostEqual(s["by_customer"]["Arif"], 20.0)


if __name__ == "__main__":
    unittest.main()
