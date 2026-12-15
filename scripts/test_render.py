"""Tests for skills/api-changelog/scripts/render_changelog.py.

Run from the repo root:
    python scripts/test_render.py
"""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "api-changelog" / "scripts"))
import render_changelog as rc  # noqa: E402

CLEAN = """# Sample Payments API 1.1.0

## Breaking changes

- `GET /refunds`: The `paymentId` query parameter is now required. Send `paymentId` with every request.
- `Refund` schema: The `reason` response field is removed. Affects:
  - `GET /refunds`
  - `POST /refunds`

## New

- `POST /payments/{paymentId}/capture`: New endpoint.
"""


def Q(items):
    """A review file with these lines under the questions heading."""
    return "Internal: don't publish.\n\n## Questions for Engineering\n\n" + items + "\n"


class Checks(unittest.TestCase):
    def test_clean_changelog_passes(self):
        self.assertEqual(rc.problems(CLEAN, Q("- [x] Q1 Answered.")), [])

    def test_open_question_blocks(self):
        found = rc.problems(CLEAN, Q("- [x] Q1 Done.\n- [ ] Q2 Is `reason` replaced?"))
        self.assertEqual(len(found), 1)
        self.assertIn("Q2", found[0])

    def test_question_without_box_counts_as_open(self):
        self.assertEqual(len(rc.problems(CLEAN, Q("1. Q1 Is `reason` replaced?\n2. [x] Q2 Done."))), 1)

    def test_no_open_questions_line_passes(self):
        self.assertEqual(rc.problems(CLEAN, "## Questions for Engineering\n\nNo open questions.\n"), [])

    def test_evidence_items_are_not_questions(self):
        review = Q("- [x] Q1 Done.") + "\n## Evidence\n\n- `GET /refunds`: `error [request-parameter-became-required]`\n"
        self.assertEqual(rc.problems(CLEAN, review), [])

    def test_rule_id_without_the_word_oasdiff_blocks(self):
        found = rc.problems(CLEAN + "- `GET /x`: Removed. `error [api-removed-without-deprecation]`\n", None)
        self.assertTrue(any("mentions oasdiff" in p for p in found))

    def test_needs_review_heading_blocks(self):
        found = rc.problems(CLEAN + "\n## Needs review\n\n- Something.\n", None)
        self.assertTrue(any("Internal section" in p for p in found))

    def test_oasdiff_mention_blocks(self):
        found = rc.problems(CLEAN + "- `GET /x`: Removed. (oasdiff: `error [api-removed]`)\n", None)
        self.assertTrue(any("mentions oasdiff" in p for p in found))

    def test_review_file_without_questions_heading_blocks(self):
        found = rc.problems(CLEAN, "Internal: don't publish.\n\n## Evidence\n\n- Nothing.\n")
        self.assertTrue(any("no questions heading" in p for p in found))

    def test_review_file_name(self):
        self.assertEqual(rc.review_path(Path("out/changelog-draft.md")).name, "changelog-draft.review.md")


class Rendering(unittest.TestCase):
    def setUp(self):
        self.page = rc.render(CLEAN, "/* css */")

    def test_title_from_h1(self):
        self.assertIn("<title>Sample Payments API 1.1.0</title>", self.page)

    def test_sections_get_classes(self):
        self.assertIn('class="cl-section cl-breaking" id="breaking-changes"', self.page)
        self.assertIn('class="cl-section cl-new" id="new"', self.page)

    def test_nested_list_and_target(self):
        self.assertIn('<span class="cl-target"><code>GET /refunds</code>:</span>', self.page)
        self.assertIn('<span class="cl-target"><code>Refund</code> schema:</span>', self.page)
        self.assertEqual(self.page.count("<ul"), self.page.count("</ul>"))
        self.assertEqual(self.page.count("<li>"), self.page.count("</li>"))
        self.assertEqual(self.page.count("<section"), self.page.count("</section>"))

    def test_html_is_escaped(self):
        page = rc.render("## New\n\n- `GET /a`: Returns <script>alert(1)</script> & more.\n", "")
        self.assertNotIn("<script>", page)
        self.assertIn("&lt;script&gt;", page)

    def test_code_is_not_formatted(self):
        page = rc.render("## New\n\n- `GET /a`: Field `**not_bold**` added.\n", "")
        self.assertIn("<code>**not_bold**</code>", page)

    def test_unsafe_link_is_dropped(self):
        page = rc.render("## New\n\n- See [docs](javascript:alert(1)).\n", "")
        self.assertNotIn("javascript:", page)

    def test_draft_banner(self):
        page = rc.render(CLEAN, "", draft_notes=["Open question in the review file: Q2"])
        self.assertIn("Draft: not for publication.", page)
        self.assertIn("is-draft", page)


class CommandLine(unittest.TestCase):
    def run_main(self, changelog_text, review_text, *flags):
        with tempfile.TemporaryDirectory() as d:
            cl = Path(d) / "changelog.md"
            cl.write_text(changelog_text, encoding="utf-8")
            if review_text is not None:
                (Path(d) / "changelog.review.md").write_text(review_text, encoding="utf-8")
            code = rc.main([str(cl), *flags])
            return code, (Path(d) / "changelog.html").exists()

    def test_blocked_writes_nothing(self):
        self.assertEqual(self.run_main(CLEAN, Q("- [ ] Q1 Open.")), (1, False))

    def test_missing_review_file_blocks(self):
        with contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(self.run_main(CLEAN, None), (1, False))
        self.assertIn("No review file", err.getvalue())

    def test_missing_review_file_renders_as_draft(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(self.run_main(CLEAN, None, "--draft"), (0, True))

    def test_draft_writes_page(self):
        self.assertEqual(self.run_main(CLEAN, Q("- [ ] Q1 Open."), "--draft"), (0, True))

    def test_windows_1252_changelog_renders(self):
        with tempfile.TemporaryDirectory() as d:
            cl = Path(d) / "changelog.md"
            cl.write_bytes((CLEAN + "- `GET /x`: Now returns \u201cpending\u201d.\n").encode("cp1252"))
            (Path(d) / "changelog.review.md").write_text(Q("- [x] Q1 Done."), encoding="utf-8")
            with contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(rc.main([str(cl)]), 0)
            self.assertIn("isn't UTF-8", err.getvalue())
            self.assertIn("\u201cpending\u201d", (Path(d) / "changelog.html").read_text(encoding="utf-8"))

    def test_clean_writes_page(self):
        self.assertEqual(self.run_main(CLEAN, Q("- [x] Q1 Done.")), (0, True))


if __name__ == "__main__":
    unittest.main(verbosity=2)
