"""Tests for scripts/review_packet.py.

Run from the repo root:
    python scripts/test_review_packet.py

These tests don't need oasdiff or the built cases.
"""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import review_packet as rp  # noqa: E402

CHANGELOG = """## Breaking changes

- `POST /refunds`: Removed.
- `GET /payments`: The `limit` query parameter is now required. Send `limit` with every request.
- `Payment` schema: The `createdAt` response field is removed. Affects `GET /payments` and `POST /payments`.

## New

- `GET /payments`: New optional `sort` query parameter.
- `GET /invented`: New endpoint.

## Deprecated

- `GET /payments/{paymentId}`: Deprecated.
"""


def change(level, rule, method, path, detail=""):
    return {"level": level, "id": rule, "method": method, "path": path, "detail": detail}


CHANGES = [
    change("error", "api-removed-without-deprecation", "POST", "/refunds"),
    change("error", "request-parameter-became-required", "GET", "/payments", "the `query` request parameter `limit` became required"),
    change("info", "new-optional-request-parameter", "GET", "/payments", "added the new optional `query` request parameter `sort`"),
    change("info", "response-optional-property-removed", "POST", "/payments", "removed the optional property `createdAt` from the response with the `201` status"),
    change("info", "endpoint-deprecated", "GET", "/payments/{paymentId}", "endpoint deprecated"),
    change("info", "api-version-not-bumped", None, None, "the version is still '1.0.0'"),
]


class Matching(unittest.TestCase):
    def setUp(self):
        self.entries = rp.entries_by_section(CHANGELOG)

    def related(self, n):
        return [e for _, e in rp.related(CHANGES[n], self.entries)]

    def test_entries_keep_their_section(self):
        self.assertEqual(self.entries[0][0], "Breaking changes")
        self.assertEqual(self.entries[3][0], "New")

    def test_narrowed_to_the_named_parameter(self):
        found = self.related(1)
        self.assertEqual(len(found), 1)
        self.assertIn("`limit`", found[0])

    def test_narrowed_to_the_named_field(self):
        found = self.related(3)
        self.assertEqual(len(found), 1)
        self.assertIn("`createdAt`", found[0])

    def test_endpoint_change_uses_its_target(self):
        self.assertEqual(self.related(4), ["`GET /payments/{paymentId}`: Deprecated."])

    def test_unmatched_entry_is_reported(self):
        extra = [e for _, e in rp.unmatched(CHANGES, self.entries)]
        self.assertEqual(extra, ["`GET /invented`: New endpoint."])

    def test_missing_entry_is_said_plainly(self):
        lines = rp.per_change([change("error", "api-removed", "DELETE", "/gone")], self.entries, CHANGELOG)
        self.assertTrue(any("no entry for this change" in l for l in lines))

    def test_non_api_notes_are_separate(self):
        lines = "\n".join(rp.per_change(CHANGES, self.entries, CHANGELOG))
        self.assertIn("### Other oasdiff notes", lines)
        self.assertNotIn("### 6.", lines)


class Evidence(unittest.TestCase):
    def test_matching_evidence_passes(self):
        review = "## Evidence\n\n- `POST /refunds`: `error [api-removed-without-deprecation]`\n"
        self.assertEqual(rp.evidence_problems(review, CHANGES), [])

    def test_wrong_level_is_reported(self):
        review = "- `POST /refunds`: `warning [api-removed-without-deprecation]`\n"
        found = rp.evidence_problems(review, CHANGES)
        self.assertEqual(len(found), 1)
        self.assertIn("rated it `error`", found[0])

    def test_unknown_rule_is_reported(self):
        found = rp.evidence_problems("`info [made-up-rule]`", CHANGES)
        self.assertIn("isn't in oasdiff's output", found[0])


SCORES = """# Results: codex

| Case | Change | Check | Notes | Auto review | Writer review |
|---|---|---|---|---|---|
| payabli-01-remove-endpoint | Endpoint removed | pass |  |  |  |
| trustly-07-remove-response-field | Optional response field removed | pass |  | pass (claude): No issues. |  |
"""


class Collect(unittest.TestCase):
    def test_set_review_changes_only_that_row(self):
        out = rp.set_review(SCORES, "payabli-01-remove-endpoint", "pass: fine")
        self.assertIn("| payabli-01-remove-endpoint | Endpoint removed | pass |  |  | pass: fine |", out)
        self.assertIn("| pass (claude): No issues. |  |", out)
        self.assertEqual(out.count("\n"), SCORES.count("\n"))

    def test_set_review_unknown_case(self):
        self.assertIsNone(rp.set_review(SCORES, "nope", "pass"))

    def run_collect(self, packets):
        with tempfile.TemporaryDirectory() as d:
            out, results = Path(d) / "review", Path(d) / "results"
            out.mkdir()
            (results / "codex").mkdir(parents=True)
            (results / "codex" / "scores.md").write_text(SCORES, encoding="utf-8")
            for name, text in packets.items():
                (out / name).write_text(text, encoding="utf-8")
            old = rp.OUT, rp.RESULTS, rp.ROOT
            rp.OUT, rp.RESULTS, rp.ROOT = out, results, Path(d)
            try:
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as err:
                    code = rp.collect()
            finally:
                rp.OUT, rp.RESULTS, rp.ROOT = old
            return code, (results / "codex" / "scores.md").read_text(encoding="utf-8"), err.getvalue()

    def test_collect_copies_verdicts_and_escapes_pipes(self):
        code, scores, _ = self.run_collect({
            "codex-payabli-01-remove-endpoint.md": "# Review\n\nVerdict: minor: says a|b\n",
            "codex-trustly-07-remove-response-field.md": "# Review\n\nVerdict:\n",
        })
        self.assertEqual(code, 0)
        self.assertIn("| minor: says a/b |", scores)
        self.assertIn("| pass (claude): No issues. |  |", scores)

    def test_collect_refuses_a_verdict_without_pass_minor_or_fail(self):
        code, scores, err = self.run_collect({"codex-payabli-01-remove-endpoint.md": "Verdict: looks good\n"})
        self.assertEqual(code, 1)
        self.assertIn("start the verdict with pass, minor, or fail", err)
        self.assertEqual(scores, SCORES)


class Rebuild(unittest.TestCase):
    def test_packet_with_a_verdict_isnt_overwritten(self):
        with tempfile.TemporaryDirectory() as d:
            old = rp.OUT, rp.ROOT
            rp.OUT, rp.ROOT = Path(d) / "review", Path(d)
            rp.OUT.mkdir()
            packet = rp.OUT / "codex-x-01.md"
            packet.write_text("Verdict: pass: fine\n", encoding="utf-8")
            try:
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as err:
                    self.assertEqual(rp.main(["codex:x-01"]), 1)
            finally:
                rp.OUT, rp.ROOT = old
            self.assertEqual(packet.read_text(encoding="utf-8"), "Verdict: pass: fine\n")
            self.assertIn("already has a verdict", err.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
