import json
import shutil
import unittest
from pathlib import Path

from scripts.seed_data import generate_seed_payload, write_seed_files


class SeedDataTests(unittest.TestCase):
    def test_seed_counts_match_plan(self) -> None:
        payload = generate_seed_payload()
        self.assertEqual(len(payload["GovernmentContract"]), 5)
        self.assertEqual(len(payload["ContractClause"]), 20)
        self.assertEqual(len(payload["ComplianceObligation"]), 30)
        self.assertEqual(len(payload["POAandM"]), 5)
        self.assertGreaterEqual(len(payload["SubcontractorFlowdown"]), 5)

    def test_navy_contract_is_crisis_contract(self) -> None:
        payload = generate_seed_payload()
        navy = next(item for item in payload["GovernmentContract"] if item["contractNumber"] == "N00024-25-C-4418")
        self.assertEqual(navy["cmmcCurrentStatus"], "Conditional")
        self.assertLessEqual(navy["overallComplianceScore"], 39)

        urgent_poams = [
            item
            for item in payload["POAandM"]
            if item["contractNumber"] == "N00024-25-C-4418" and item["conditionalWindowExpiry"] <= "2026-04-27"
        ]
        self.assertGreaterEqual(len(urgent_poams), 2)

    def test_seed_status_distribution(self) -> None:
        payload = generate_seed_payload()
        statuses = [item["status"] for item in payload["ComplianceObligation"]]
        self.assertEqual(statuses.count("Compliant"), 12)
        self.assertEqual(statuses.count("At Risk"), 9)
        self.assertEqual(statuses.count("Non-Compliant"), 6)
        self.assertEqual(statuses.count("Pending Review"), 3)

    def test_seed_files_write_to_disk(self) -> None:
        temp_dir = Path("fixtures/test-output")
        if temp_dir.exists():
            shutil.rmtree(temp_dir)
        try:
            written = write_seed_files(temp_dir)
            self.assertIn("summary", written)
            summary = json.loads(Path(written["summary"]).read_text(encoding="utf-8"))
            self.assertEqual(summary["GovernmentContract"], 5)
        finally:
            if temp_dir.exists():
                shutil.rmtree(temp_dir)


if __name__ == "__main__":
    unittest.main()
