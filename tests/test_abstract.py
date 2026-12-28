"""Offline checks for the plain-English abstract helper."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills" / "ye-skill" / "scripts" / "check_abstract.py"


def run(text, *args):
    return subprocess.run([sys.executable, "-B", str(SCRIPT), *args], input=text.encode("utf8"),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)


class AbstractChecks(unittest.TestCase):
    def test_budget(self):
        sample = "We tested two inputs. (1) Both worked. (2) Timing differed."
        item = run(sample, "--max-words", "10", "--numbered", "2")
        self.assertEqual(item.returncode, 0)
        report = json.loads(item.stdout)
        self.assertEqual(report["whitespace_words"], 10)
        self.assertEqual(report["words_without_finding_labels"], 8)
        self.assertEqual(report["sentence_words"], [4, 2, 2])
        self.assertEqual(run(sample, "--max-words", "9").returncode, 1)

    def test_numbers_and_acronyms(self):
        text = "We measured travel time (TT). (1) TT fell by 0.5 s. (2) See Fig. 2."
        item = run(text, "--numbered", "2")
        self.assertEqual(item.returncode, 0)
        report = json.loads(item.stdout)
        self.assertEqual(len(report["sentence_words"]), 3)
        self.assertFalse(report["review_sentences"])

    def test_mixed_markers(self):
        text = "（1） Cars stopped. (3) Vans continued. (3) Trucks slowed."
        self.assertEqual(run(text, "--numbered", "3").returncode, 1)

    def test_inspection_keeps_the_text_private(self):
        text = "The queue grew (n = 41)."
        item = run(text, "--numbered", "0")
        self.assertEqual(item.returncode, 0)
        self.assertIn("inspect_parenthetical_numbers", json.loads(item.stdout)["review_sentences"]["1"])
        self.assertNotIn(text.encode(), item.stdout + item.stderr)

    def test_reject_blank(self):
        self.assertEqual(run("   ").returncode, 2)


if __name__ == "__main__":
    unittest.main()
