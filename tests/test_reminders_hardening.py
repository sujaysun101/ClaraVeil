import sys
import unittest
from datetime import date

sys.path.insert(0, "tools")
from reminders import days_until, due_notices, overdue_notices, review_due


class TestRemindersHardening(unittest.TestCase):
    def test_negative_lead_days_rejected(self):
        with self.assertRaises(ValueError):
            review_due(date(2026, 12, 31), date(2026, 12, 30), lead_days=-1)

    def test_include_overdue_and_overdue_notices(self):
        today = date(2026, 12, 30)
        notices = [
            {"id": "past", "review_date": date(2026, 12, 1)},
            {"id": "soon", "review_date": date(2027, 1, 10)},
            {"id": "later", "review_date": date(2027, 6, 1)},
        ]
        self.assertEqual([n["id"] for n in due_notices(notices, today, 30)], ["soon"])
        self.assertEqual(
            [n["id"] for n in due_notices(notices, today, 30, include_overdue=True)],
            ["past", "soon"],
        )
        self.assertEqual([n["id"] for n in overdue_notices(notices, today)], ["past"])
        self.assertEqual(days_until(date(2026, 12, 1), today), -29)


if __name__ == "__main__":
    unittest.main()
