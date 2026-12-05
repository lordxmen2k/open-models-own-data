import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from readiness.triage import Artefact, classify, load_priors, render, triage


class TriageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.priors = load_priors()

    def test_classification_by_extension(self):
        self.assertEqual(classify(Artefact("notes.md")), "machine_readable")
        self.assertEqual(classify(Artefact("call.mp3")), "needs_transcription")
        self.assertEqual(classify(Artefact("scan.png")), "needs_ocr")
        self.assertEqual(classify(Artefact("contract.pdf")), "needs_layout_parse")
        self.assertEqual(classify(Artefact("batch.cbl")), "needs_code_extraction")

    def test_unknown_extension_is_not_blocked(self):
        self.assertEqual(classify(Artefact("mystery.xyz")), "unknown")

    def test_explicit_block_reason_wins(self):
        self.assertEqual(
            classify(Artefact("notes.md", blocked_reason="no owner")), "blocked"
        )

    def test_mostly_readable_routes_to_retrieval(self):
        items = [Artefact(f"a{i}.md") for i in range(9)] + [Artefact("b.pdf")]
        result = triage(items, self.priors)
        self.assertEqual(result.route, "retrieval")
        self.assertGreaterEqual(result.readiness_ratio, 0.7)

    def test_messy_but_unlockable_does_not_say_clean_first(self):
        items = (
            [Artefact(f"s{i}.png") for i in range(6)]
            + [Artefact(f"a{i}.mp3") for i in range(3)]
            + [Artefact("notes.md")]
        )
        result = triage(items, self.priors)
        self.assertEqual(result.route, "unlock_then_retrieve")
        self.assertIn("unlock", result.rationale.lower())
        self.assertNotIn("clean your data", result.rationale.lower())
        self.assertTrue(result.unlock_paths)

    def test_blocked_majority_stops(self):
        items = [Artefact(f"a{i}.md", blocked_reason="no permission") for i in range(8)]
        items.append(Artefact("b.md"))
        result = triage(items, self.priors)
        self.assertEqual(result.route, "stop")
        self.assertGreater(result.blocked_ratio, 0.5)

    def test_empty_corpus(self):
        result = triage([], self.priors)
        self.assertEqual(result.route, "empty")
        self.assertEqual(result.total, 0)

    def test_success_selection_caveat_always_attached(self):
        result = triage([Artefact("a.png")], self.priors)
        self.assertTrue(any("underrepresent" in c for c in result.caveats))

    def test_render_reports_ratios(self):
        text = render(triage([Artefact("a.md"), Artefact("b.png")], self.priors))
        self.assertIn("readiness ratio", text)
        self.assertIn("blocked ratio", text)


if __name__ == "__main__":
    unittest.main()