import unittest
from decimal import Decimal
from tempfile import TemporaryDirectory
from pathlib import Path

import main


class ExpenseTests(unittest.TestCase):
    def setUp(self):
        self.rows = main.load_expenses(main.DATA_FILE)

    def test_sample(self):
        self.assertEqual(len(self.rows), 18)
        self.assertEqual(main.total_spent(self.rows), 5028)
        self.assertEqual(main.biggest_expense(self.rows)["description"], "Python textbook")

    def test_categories(self):
        self.assertEqual(main.totals_by_category(self.rows),
                         dict(Bills=1097, Food=1412, Leisure=430, Study=984, Travel=1105))

    def test_months(self):
        self.assertEqual(main.grouped_totals(self.rows, "date"), {
            "2026-10": Decimal("1500.25"), "2026-11": Decimal("1893.25"),
            "2026-12": Decimal("1634.50")})

    def test_empty(self):
        self.assertIsNone(main.biggest_expense([]))
        self.assertEqual(main.total_spent([]), 0)

    def test_bad_rows(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "expenses.csv"
            for row in ["2026-02-30,A,B,1", "2026-02-01,A,B,NaN",
                        "2026-02-01,A,B,1.234", "2026-02-01,,B,10"]:
                path.write_text("date,category,description,amount\n" + row)
                with self.subTest(row=row), self.assertRaisesRegex(ValueError, "line 2"):
                    main.load_expenses(path)
