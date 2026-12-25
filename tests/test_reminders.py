
import unittest,sys; sys.path.insert(0,"tools")
from datetime import date
from reminders import review_due, days_until, due_notices
class T(unittest.TestCase):
 def test_window(self):
  self.assertTrue(review_due(date(2027,1,20), date(2026,12,25)))
  self.assertFalse(review_due(date(2027,6,1), date(2026,12,25)))
  self.assertEqual(days_until(date(2027,1,20), date(2026,12,25)),26)
 def test_due_list(self):
  ns=[{"name":"a","review_date":date(2027,1,10)},{"name":"b","review_date":date(2027,9,1)}]
  self.assertEqual([n["name"] for n in due_notices(ns, date(2026,12,25))],["a"])
if __name__=="__main__": unittest.main()
