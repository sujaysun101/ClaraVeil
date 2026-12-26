import unittest, sys; sys.path.insert(0, "tools")
from export_check import ExportPackage, missing_sections, section_counts, is_complete, completeness_report

FULL = ExportPackage("subj-1", {"profile": [{"id": 1}], "consents": [{"id": 1}, {"id": 2}], "documents": [{"id": 1}], "audit_log": [{"id": 1}, {"id": 2}, {"id": 3}]})
PARTIAL = ExportPackage("subj-2", {"profile": [{"id": 1}], "documents": []})

class T(unittest.TestCase):
    def test_complete(self):
        self.assertTrue(is_complete(FULL)); self.assertEqual(missing_sections(FULL), [])
    def test_missing_and_empty(self):
        self.assertEqual(missing_sections(PARTIAL), ["consents", "documents", "audit_log"])
        self.assertFalse(is_complete(PARTIAL))
    def test_counts(self):
        self.assertEqual(section_counts(FULL), {"audit_log": 3, "consents": 2, "documents": 1, "profile": 1})
    def test_report(self):
        r = completeness_report(FULL)
        self.assertTrue(r["complete"]); self.assertEqual(r["total_records"], 7); self.assertEqual(r["coverage"], 1.0)
        r2 = completeness_report(PARTIAL)
        self.assertEqual(r2["coverage"], 0.25); self.assertEqual(r2["present"], ["profile"])
    def test_custom_required(self):
        self.assertTrue(is_complete(PARTIAL, required=("profile",)))

if __name__ == "__main__": unittest.main()
