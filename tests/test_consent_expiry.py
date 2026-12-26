import sys, unittest
from datetime import date
sys.path.insert(0, "tools")
from consent_expiry import ConsentRecord, days_until_expiry, is_expired, expired_records, expiring_within

TODAY = date(2026, 12, 25)
RECS = [
    ConsentRecord("alice", date(2026, 1, 1), 365),
    ConsentRecord("bob", date(2025, 1, 1), 300),
    ConsentRecord("carol", date(2026, 12, 1), 30),
]

class T(unittest.TestCase):
    def test_days_until(self):
        self.assertEqual(days_until_expiry(RECS[0], TODAY), 7)
        self.assertEqual(days_until_expiry(RECS[2], TODAY), 6)
    def test_expired(self):
        self.assertTrue(is_expired(RECS[1], TODAY))
        self.assertFalse(is_expired(RECS[0], TODAY))
        self.assertEqual([r.subject for r in expired_records(RECS, TODAY)], ["bob"])
    def test_expiring_within(self):
        self.assertEqual([r.subject for r in expiring_within(RECS, TODAY, 10)], ["carol", "alice"])
        self.assertEqual(expiring_within(RECS, TODAY, 3), [])

if __name__ == "__main__":
    unittest.main()
