import unittest
from datetime import date

from tools.consent_expiry import ConsentRecord, expiring_within, expiry_summary


class ConsentExpiryValidationTests(unittest.TestCase):
    def test_negative_valid_days_rejected(self):
        with self.assertRaises(ValueError):
            ConsentRecord(subject="alice", granted_on=date(2026, 1, 1), valid_days=-1)

    def test_negative_window_days_rejected(self):
        rec = ConsentRecord(subject="alice", granted_on=date(2026, 1, 1), valid_days=30)
        with self.assertRaises(ValueError):
            expiring_within([rec], date(2026, 1, 10), window_days=-5)

    def test_expiry_summary_counts(self):
        today = date(2026, 6, 1)
        records = [
            ConsentRecord(subject="overdue", granted_on=date(2026, 1, 1), valid_days=30),
            ConsentRecord(subject="soon", granted_on=date(2026, 5, 15), valid_days=30),
            ConsentRecord(subject="active", granted_on=date(2026, 5, 15), valid_days=365),
        ]
        self.assertEqual(
            expiry_summary(records, today, window_days=30),
            {"expired": 1, "expiring_soon": 1, "active": 1, "total": 3},
        )


if __name__ == "__main__":
    unittest.main()
