
import unittest
import pandas as pd

from expense_analysis import clean_expenses


class TestExpenseCleaning(unittest.TestCase):

    def create_data(self, records):
        return pd.DataFrame(
            records,
            columns=["Date", "Category", "Description", "Amount"]
        )

    # Test 1: Normal valid records
    def test_normal_records(self):
        df = self.create_data([
            ["2026-12-01", "Food", "Lunch", 150],
            ["2026-12-02", "Travel", "Bus", 40]
        ])

        result = clean_expenses(df)

        self.assertEqual(len(result), 2)
        self.assertEqual(result["Amount"].sum(), 190)

    # Test 2: Duplicate record removal
    def test_duplicate_removal(self):
        df = self.create_data([
            ["2026-12-01", "Food", "Lunch", 150],
            ["2026-12-01", "Food", "Lunch", 150]
        ])

        result = clean_expenses(df)

        self.assertEqual(len(result), 1)

    # Test 3: Missing amount handling
    def test_missing_amount(self):
        df = self.create_data([
            ["2026-12-01", "Food", "Lunch", 100],
            ["2026-12-02", "Food", "Dinner", None],
            ["2026-12-03", "Food", "Snacks", 300]
        ])

        result = clean_expenses(df)

        self.assertEqual(result["Amount"].iloc[1], 200)
        self.assertFalse(result["Amount"].isnull().any())

    # Test 4: Negative amount removal
    def test_negative_amount(self):
        df = self.create_data([
            ["2026-12-01", "Food", "Lunch", 150],
            ["2026-12-02", "Food", "Invalid", -50]
        ])

        result = clean_expenses(df)

        self.assertEqual(len(result), 1)
        self.assertTrue((result["Amount"] >= 0).all())

    # Test 5: Zero amount boundary case
    def test_zero_amount(self):
        df = self.create_data([
            ["2026-12-01", "Food", "Free sample", 0]
        ])

        result = clean_expenses(df)

        self.assertEqual(len(result), 1)
        self.assertEqual(result["Amount"].iloc[0], 0)

    # Test 6: Invalid date removal
    def test_invalid_date(self):
        df = self.create_data([
            ["2026-12-01", "Food", "Lunch", 150],
            ["invalid-date", "Food", "Dinner", 200]
        ])

        result = clean_expenses(df)

        self.assertEqual(len(result), 1)

    # Test 7: Missing category handling
    def test_missing_category(self):
        df = self.create_data([
            ["2026-12-01", None, "Stationery", 100]
        ])

        result = clean_expenses(df)

        self.assertEqual(result["Category"].iloc[0], "Other")

    # Test 8: Empty dataset boundary case
    def test_empty_dataset(self):
        df = self.create_data([])

        result = clean_expenses(df)

        self.assertEqual(len(result), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
