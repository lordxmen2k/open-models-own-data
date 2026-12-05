import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from operating_model.operating import Capacity, evaluate, load_priors, render


class OperatingModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.priors = load_priors()

    def test_escalation_when_capacity_covers_exceptions(self):
        d = evaluate(Capacity(10_000, 0.9, 20, 4, 4), self.priors)
        self.assertEqual(d.model, "escalation")
        self.assertTrue(d.feasible)
        self.assertAlmostEqual(d.exceptions_per_day, 1000)

    def test_insufficient_capacity_forces_approval(self):
        d = evaluate(Capacity(100_000, 0.9, 60, 1, 2), self.priors)
        self.assertEqual(d.model, "approval")
        self.assertFalse(d.feasible)
        self.assertIn("cannot review its own exceptions", d.rationale)

    def test_autonomy_below_floor_does_not_claim_escalation_evidence(self):
        d = evaluate(Capacity(1_000, 0.5, 10, 10, 8), self.priors)
        self.assertEqual(d.model, "approval")
        self.assertIn("does not apply", d.rationale)

    def test_zero_reviewers_is_infeasible_not_a_crash(self):
        d = evaluate(Capacity(1_000, 0.9, 10, 0, 0), self.priors)
        self.assertFalse(d.feasible)
        self.assertEqual(d.utilisation, float("inf"))

    def test_rejects_autonomy_above_one(self):
        with self.assertRaises(ValueError):
            Capacity(100, 1.5, 10, 1, 1)

    def test_rejects_negative_review_seconds(self):
        with self.assertRaises(ValueError):
            Capacity(100, 0.9, -5, 1, 1)

    def test_caveats_attached(self):
        d = evaluate(Capacity(10_000, 0.9, 20, 4, 4), self.priors)
        self.assertTrue(d.caveats)
        self.assertTrue(any("Median" in c or "median" in c for c in d.caveats))

    def test_render_shows_utilisation(self):
        text = render(evaluate(Capacity(10_000, 0.9, 20, 4, 4), self.priors))
        self.assertIn("reviewer utilisation", text)
        self.assertIn("exceptions per day", text)


if __name__ == "__main__":
    unittest.main()