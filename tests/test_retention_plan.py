from datetime import date
import unittest

from tools.retention_plan import RetentionRecord, plan_purge


class RetentionPlanTests(unittest.TestCase):
    def test_respects_legal_hold_and_category_windows(self) -> None:
        records = [
            RetentionRecord("R-1", "telemetry", date(2025, 1, 1)),
            RetentionRecord("R-2", "telemetry", date(2025, 1, 1), legal_hold=True),
            RetentionRecord("R-3", "telemetry", date(2026, 12, 15)),
            RetentionRecord("R-4", "unknown_cat", date(2020, 1, 1)),
        ]
        res = plan_purge(records, {"telemetry": 365}, date(2027, 1, 2))
        self.assertEqual(res["purge_eligible"], ["R-1"])
        self.assertEqual(res["legal_hold_protected"], ["R-2"])
        self.assertEqual(res["retained"], ["R-3", "R-4"])


if __name__ == "__main__":
    unittest.main()
