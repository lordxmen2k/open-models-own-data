import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from decision.decision import Workload, evaluate, load_priors, render


class DecisionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.priors = load_priors()

    def test_no_platform_team_blocks_inhouse(self):
        d = evaluate(Workload(50_000, "internal", False, True), self.priors)
        self.assertEqual(d.recommendation, "external")
        self.assertTrue(d.blocked)
        self.assertIn("skill_gap", [g.name for g in d.gates])

    def test_regulated_data_without_block_suggests_self_host(self):
        d = evaluate(Workload(50_000, "regulated", True, True), self.priors)
        self.assertEqual(d.recommendation, "self_host")
        self.assertFalse(d.blocked)

    def test_small_public_workload_defers(self):
        d = evaluate(Workload(100, "public", True, True), self.priors)
        self.assertEqual(d.recommendation, "defer")

    def test_inability_to_absorb_failure_warns_without_blocking(self):
        d = evaluate(Workload(50_000, "internal", True, False), self.priors)
        names = [g.name for g in d.gates]
        self.assertIn("failure_tolerance", names)
        gate = next(g for g in d.gates if g.name == "failure_tolerance")
        self.assertFalse(gate.blocks)
        self.assertFalse(d.blocked)

    def test_rejects_unknown_sensitivity(self):
        with self.assertRaises(ValueError):
            Workload(100, "top_secret", True, True)

    def test_rejects_negative_volume(self):
        with self.assertRaises(ValueError):
            Workload(-1, "public", True, True)

    def test_does_not_compute_cost(self):
        d = evaluate(Workload(50_000, "internal", True, True), self.priors)
        self.assertIn("calculator", d.handoff)
        self.assertNotIn("total_cost", d.handoff)
        self.assertNotIn("tco", d.handoff)

    def test_outcome_context_is_not_presented_as_probability(self):
        d = evaluate(Workload(50_000, "internal", True, True), self.priors)
        self.assertIn("not probabilities", d.outcome_context["interpretation"])

    def test_render_includes_caveats(self):
        d = evaluate(Workload(50_000, "internal", False, True), self.priors)
        text = render(d)
        self.assertIn("BLOCKS", text)
        self.assertIn("caveat:", text)


if __name__ == "__main__":
    unittest.main()