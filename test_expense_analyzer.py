import unittest

from expense_analyzer import get_alert, monthly_summary, category_analysis


class ExpenseAnalyzerTests(unittest.TestCase):
    def setUp(self):
        self.transactions = [
            {"date": "2026-09-01", "type": "income", "category": "Salary", "description": "Monthly salary", "amount": 20000},
            {"date": "2026-09-03", "type": "expense", "category": "Food", "description": "Groceries", "amount": 3000},
            {"date": "2026-09-10", "type": "expense", "category": "Travel", "description": "Bus pass", "amount": 1000},
            {"date": "2026-09-15", "type": "expense", "category": "Food", "description": "Restaurant", "amount": 1500}
        ]

    def test_monthly_summary(self):
        result = monthly_summary(self.transactions, "2026-09")
        self.assertEqual(result["income"], 20000)
        self.assertEqual(result["expenses"], 5500)
        self.assertEqual(result["savings"], 14500)
        self.assertAlmostEqual(result["savings_rate"], 72.5)

    def test_category_ranking(self):
        ranking, total = category_analysis(self.transactions, "2026-09")
        self.assertEqual(ranking[0], ("Food", 4500))
        self.assertEqual(total, 5500)

    def test_budget_alert_rules(self):
        self.assertEqual(get_alert(70)[0], "SAFE")
        self.assertEqual(get_alert(80)[0], "CAUTION")
        self.assertEqual(get_alert(95)[0], "WARNING")
        self.assertEqual(get_alert(110)[0], "EXCEEDED")


if __name__ == "__main__":
    unittest.main()
