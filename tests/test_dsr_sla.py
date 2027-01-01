import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.dsr_sla import DsrTicket, classify_sla, due_date, summarize_queue


class TestDsrSla(unittest.TestCase):
    def test_standard_30_day_due_date_and_extension(self):
        t = DsrTicket("DSR-1", date(2026, 12, 1), "subj-a")
        self.assertEqual(due_date(t), date(2026, 12, 31))
        ext = DsrTicket("DSR-2", date(2026, 12, 1), "subj-b", extended=True)
        self.assertEqual(due_date(ext), date(2027, 3, 1))

    def test_classification_states(self):
        items = [
            DsrTicket("done", date(2026, 11, 1), "s1", completed=True),
            DsrTicket("late", date(2026, 11, 15), "s2"),
            DsrTicket("soon", date(2026, 12, 2), "s3"),
            DsrTicket("ok", date(2026, 12, 20), "s4"),
        ]
        summary = summarize_queue(items, as_of=date(2026, 12, 29), warn_days=5)
        self.assertEqual(
            summary["counts"],
            {"completed": 1, "overdue": 1, "escalate": 1, "on_track": 1},
        )

    def test_negative_warn_days_rejected(self):
        t = DsrTicket("DSR-9", date(2026, 12, 1), "subj-z")
        with self.assertRaises(ValueError):
            classify_sla(t, as_of=date(2026, 12, 10), warn_days=-1)


if __name__ == "__main__":
    unittest.main()
