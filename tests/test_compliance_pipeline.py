import unittest

from foundry.transforms.compliance_pipeline import (
    build_writeback_payload,
    compute_overall_compliance_score,
    normalize_clause_number,
)


class CompliancePipelineTests(unittest.TestCase):
    def test_normalize_clause_number_common_variants(self) -> None:
        self.assertEqual(normalize_clause_number("DFARS 252.204-7021"), "DFARS-252.204-7021")
        self.assertEqual(normalize_clause_number("far 52.204-21"), "FAR-52.204-21")

    def test_compute_overall_compliance_score_handles_empty(self) -> None:
        self.assertEqual(compute_overall_compliance_score([]), 0)

    def test_compute_overall_compliance_score_rounds(self) -> None:
        obligations = [
            {"status": "Compliant"},
            {"status": "Compliant"},
            {"status": "At Risk"},
        ]
        self.assertEqual(compute_overall_compliance_score(obligations), 67)

    def test_unknown_clause_is_still_staged(self) -> None:
        contract = {
            "contractNumber": "TEST-001",
            "lastSprsAffirmationDate": "2026-01-01",
        }
        payload = build_writeback_payload(
            contract=contract,
            extracted_rows=[
                {
                    "clauseNumber": "DFARS 252.204-7999",
                    "clauseTitle": "Unknown Clause",
                    "obligationText": "Do the thing.",
                    "dueDate": "2026-05-01",
                    "hasFlowdown": False,
                }
            ],
            clause_lookup={},
        )
        staged = payload["ComplianceObligation"][0]
        self.assertEqual(staged["clauseId"], "DFARS-252.204-7999")
        self.assertEqual(staged["status"], "Pending Review")


if __name__ == "__main__":
    unittest.main()

