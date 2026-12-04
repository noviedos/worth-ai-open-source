import unittest
from worth_ai_open_source.fitment import Vehicle, compare_vehicle, normalize_identifier


class FitmentTests(unittest.TestCase):
    def setUp(self):
        self.records = [{
            "part_number": "SYN-100", "vehicle": {"year": 2021, "make": "Honda", "model": "CB500F"},
            "claim_status": "manufacturer_listed",
            "evidence": [{"source": "Synthetic example", "reference": "https://example.invalid/catalog", "retrieved_on": "2026-01-01"}],
        }]

    def test_normalization_only_removes_formatting(self):
        self.assertEqual(normalize_identifier("CB 500-F"), "cb500f")
        self.assertNotEqual(normalize_identifier("CB500F"), normalize_identifier("CB500X"))

    def test_exact_application_is_only_a_candidate(self):
        result = compare_vehicle(self.records, {"year": 2021, "make": "HONDA", "model": "CB 500-F"})[0]
        self.assertEqual(result["status"], "exact_candidate")
        self.assertIn("human verification", result["reason"])

    def test_year_mismatch_does_not_infer_range(self):
        result = compare_vehicle(self.records, {"year": 2022, "make": "Honda", "model": "CB500F"})[0]
        self.assertEqual(result["status"], "no_match")

    def test_unverified_match_requires_review(self):
        self.records[0]["claim_status"] = "unverified"
        result = compare_vehicle(self.records, {"year": 2021, "make": "Honda", "model": "CB500F"})[0]
        self.assertEqual(result["status"], "needs_review")

    def test_boolean_is_not_a_valid_year(self):
        with self.assertRaises(ValueError):
            Vehicle.from_mapping({"year": True, "make": "Honda", "model": "CB500F"})


if __name__ == "__main__":
    unittest.main()
