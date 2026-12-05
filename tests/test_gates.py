import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(script, *args):
    return subprocess.run(
        [sys.executable, str(ROOT / "tools" / script), *args],
        capture_output=True,
        text=True,
    )


class GateTests(unittest.TestCase):
    def test_check_asof_passes_today(self):
        result = run("check_asof.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("within their class time-to-live", result.stdout)

    def test_check_asof_fails_in_the_future(self):
        result = run("check_asof.py", "--today", "2029-01-01")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("expired", result.stdout)

    def test_check_asof_warn_only_does_not_fail(self):
        result = run("check_asof.py", "--today", "2029-01-01", "--warn-only")
        self.assertEqual(result.returncode, 0)

    def test_price_class_has_the_shortest_ttl(self):
        with open(ROOT / "data" / "ttl_classes.json", encoding="utf-8") as fh:
            classes = json.load(fh)["classes_days"]
        self.assertEqual(min(classes, key=classes.get), "price")

    def test_ttl_classes_have_a_single_source(self):
        for name in ("priors.json", "hardware.json"):
            with open(ROOT / "data" / name, encoding="utf-8") as fh:
                meta = json.load(fh)["_meta"]
            self.assertNotIn("ttl_classes_days", meta, f"{name} duplicates the class table")
            self.assertEqual(meta.get("ttl_classes"), "data/ttl_classes.json")

    def test_verify_passes(self):
        result = run("verify.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("editorial contract satisfied", result.stdout)

    def test_verify_detects_stale_tables(self):
        tables = ROOT / "docs" / "tables.md"
        original = tables.read_text(encoding="utf-8")
        try:
            tables.write_text(original + "\nstale line\n", encoding="utf-8")
            result = run("verify.py")
            self.assertEqual(result.returncode, 1)
            self.assertIn("stale", result.stdout)
        finally:
            subprocess.run(
                [sys.executable, str(ROOT / "tools" / "build_tables.py")],
                check=True,
                capture_output=True,
            )

    def test_every_prior_has_an_https_source(self):
        with open(ROOT / "data" / "priors.json", encoding="utf-8") as fh:
            priors = json.load(fh)["priors"]
        self.assertGreater(len(priors), 10)
        for entry in priors:
            self.assertTrue(entry["source_url"].startswith("https://"), entry["id"])


if __name__ == "__main__":
    unittest.main()