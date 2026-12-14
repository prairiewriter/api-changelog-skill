"""Tests for scripts/score.py.

Run from the repo root:
    python scripts/test_score.py

Each test builds a throwaway copy of the evals folder layout, so it never
touches your real results.
"""

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score  # noqa: E402

CASE = "sample-payments-03-param-required"
ANSWER = {"case": CASE, "title": "Optional query parameter made required",
          "must_mention": ["limit"], "expect": "breaking"}
CHANGELOG = "## Breaking changes\n\n- `GET /payments`: The `limit` query parameter is now required. Send `limit` with every request.\n"
REVIEW = ("Internal: don't publish. Questions and evidence for changelog-claude.md.\n\n"
          "## Questions for Engineering\n\n- [ ] Q1. `GET /payments`: What's the default?\n\n"
          "## Evidence\n\n- `GET /payments`: `error [request-parameter-became-required]`\n")


class Scoring(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.saved = (score.ROOT, score.WORK, score.ANSWERS)
        score.ROOT, score.WORK, score.ANSWERS = root, root / "evals" / "work", root / "evals" / "answers"
        score.ANSWERS.mkdir(parents=True)
        (score.ANSWERS / f"{CASE}.json").write_text(json.dumps(ANSWER), encoding="utf-8")
        self.case = score.WORK / CASE
        self.case.mkdir(parents=True)
        self.results = root / "evals" / "results" / "claude"

    def tearDown(self):
        score.ROOT, score.WORK, score.ANSWERS = self.saved
        self.tmp.cleanup()

    def write(self, name, text, encoding="utf-8"):
        (self.case / name).write_bytes(text.encode(encoding))

    def log(self, text="session output"):
        self.results.mkdir(parents=True, exist_ok=True)
        (self.results / f"{CASE}.log").write_text(text, encoding="utf-8")

    def row(self):
        with contextlib.redirect_stdout(io.StringIO()):
            score.main("claude")
        table = (self.results / "scores.md").read_text(encoding="utf-8")
        line = next(l for l in table.splitlines() if l.startswith(f"| {CASE} "))
        return table, [c.strip() for c in line.strip("|").split("|")]

    def test_clean_output_passes(self):
        self.write("changelog-claude.md", CHANGELOG)
        self.write("changelog-claude.review.md", REVIEW)
        _, cells = self.row()
        self.assertEqual(cells[2], "pass")

    def test_never_run_is_not_run(self):
        _, cells = self.row()
        self.assertEqual(cells[2], "not run")

    def test_ran_without_changelog_fails(self):
        self.log()
        self.write("changelog-claude.review.md", REVIEW)
        _, cells = self.row()
        self.assertEqual(cells[2], "FAIL")
        self.assertIn("agent ran but wrote no changelog", cells[3])

    def test_encoding_counted_when_no_changelog(self):
        self.log()
        self.write("changelog-claude.review.md", REVIEW.replace("default?", "default \u201cpage\u201d size?"), "cp1252")
        table, cells = self.row()
        self.assertEqual(cells[2], "FAIL")
        self.assertIn("review file isn't UTF-8", cells[3])
        self.assertIn("Files that aren't UTF-8: 1.", table)

    def test_misplaced_is_a_note_and_counted(self):
        self.write("changelog-claude.md", CHANGELOG)
        self.write("changelog-claude.review.md", REVIEW)
        self.log("output\n[run-evals] The agent saved changelog-claude.md in C:\\x, not in C:\\y. Recovered.")
        table, cells = self.row()
        self.assertEqual(cells[2], "pass")
        self.assertIn("saved in the wrong folder", cells[3])
        self.assertIn("Saved in the wrong folder: 1.", table)

    def test_windows_1252_is_a_note_not_a_crash(self):
        self.write("changelog-claude.md", CHANGELOG)
        self.write("changelog-claude.review.md", REVIEW.replace("default?", "default \u201cpage\u201d size?"), "cp1252")
        table, cells = self.row()
        self.assertEqual(cells[2], "pass")
        self.assertIn("review file isn't UTF-8", cells[3])
        self.assertIn("Files that aren't UTF-8: 1.", table)

    def test_review_without_internal_line_fails(self):
        self.write("changelog-claude.md", CHANGELOG)
        self.write("changelog-claude.review.md", REVIEW.replace("Internal: don't publish.", "Notes."))
        _, cells = self.row()
        self.assertEqual(cells[2], "FAIL")
        self.assertIn("Internal line", cells[3])

    def test_review_without_evidence_fails(self):
        self.write("changelog-claude.md", CHANGELOG)
        self.write("changelog-claude.review.md", REVIEW.split("## Evidence")[0])
        _, cells = self.row()
        self.assertEqual(cells[2], "FAIL")
        self.assertIn("no Evidence heading", cells[3])

    def test_leak_fails(self):
        self.write("changelog-claude.md", CHANGELOG + "\n## Needs review\n\n- Q\n")
        self.write("changelog-claude.review.md", REVIEW)
        _, cells = self.row()
        self.assertEqual(cells[2], "FAIL")

    def test_missing_review_file_fails(self):
        self.write("changelog-claude.md", CHANGELOG)
        _, cells = self.row()
        self.assertEqual(cells[2], "FAIL")
        self.assertIn("no review file", cells[3])


if __name__ == "__main__":
    unittest.main(verbosity=2)
