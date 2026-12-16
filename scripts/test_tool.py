"""Tests for skills/api-changelog/scripts/changelog_tool.py.

Run from the repo root:
    python scripts/test_tool.py

Most tests replace oasdiff with recorded output. The last test runs the real
oasdiff on an eval case, so it only runs where oasdiff is installed and the
cases are built (in CI, and after scripts/setup.ps1).
"""

import contextlib
import os
import subprocess
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "api-changelog" / "scripts"))
import changelog_tool as tool  # noqa: E402

# Recorded from a real run on the trustly-03 case (oasdiff 1.35.0).
RECORDED = """2 changes: 1 error, 0 warning, 1 info
error   [request-parameter-became-required] at after.yaml
        in API POST /accounts/tokenize
                the 'query' request parameter 'verifyAccount' became required

info    [api-version-not-bumped]
        in info
                a breaking change was detected but the version is still '1.0.0'
"""

BEFORE = "openapi: 3.1.0\npaths:\n  /accounts/tokenize:\n    post:\n      parameters:\n        - name: verifyAccount\n          in: query\n          required: false\n"
AFTER = BEFORE.replace("required: false", "required: true")
CHANGELOG = "## Breaking changes\n\n- `POST /accounts/tokenize`: The `verifyAccount` query parameter is now required. Send `verifyAccount` with every request.\n"
REVIEW = ("Internal: don't publish. Questions and evidence for changelog.md.\n\n## Questions for Engineering\n\n"
          "- [ ] Q1. `POST /accounts/tokenize`: When does this take effect?\n\n## Evidence\n\n"
          "- `POST /accounts/tokenize`: `error [request-parameter-became-required]`\n")


def quiet(fn, *args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = fn(*args)
    return code, out.getvalue() + err.getvalue()


class Parsing(unittest.TestCase):
    def test_parses_recorded_output(self):
        changes = tool.parse_changes(RECORDED)
        self.assertEqual(len(changes), 2)
        self.assertEqual(changes[0]["level"], "error")
        self.assertEqual(changes[0]["id"], "request-parameter-became-required")
        self.assertEqual((changes[0]["method"], changes[0]["path"]), ("POST", "/accounts/tokenize"))
        self.assertIsNone(changes[1]["path"])  # "in info" isn't an API change

    def test_no_changes(self):
        self.assertEqual(tool.parse_changes("No changes to report\n"), [])

    def test_names(self):
        self.assertEqual(tool.names("`GET /a` `limit` `error [x-y]`"), ["/a", "limit"])

    def test_swagger2_detected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "s.yaml"
            p.write_text('swagger: "2.0"\ninfo: {}\n', encoding="utf-8")
            self.assertTrue(tool.is_swagger2(p))
            p.write_text("openapi: 3.1.0\n", encoding="utf-8")
            self.assertFalse(tool.is_swagger2(p))


class Workflow(unittest.TestCase):
    """prepare and check, with oasdiff replaced by recorded output."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        (self.d / "before.yaml").write_text(BEFORE, encoding="utf-8")
        (self.d / "after.yaml").write_text(AFTER, encoding="utf-8")
        self.changelog = self.d / "changelog.md"
        self.saved = (tool.find_oasdiff, tool.run)
        tool.find_oasdiff = lambda: "oasdiff"
        self.output = RECORDED

        real_run = self.saved[1]
        self.version = "oasdiff version 1.35.0\n"
        self.calls = []
        self.fail_with = None

        def fake_run(cmd):
            if cmd[0] == "git":
                return real_run(cmd)  # --base-ref tests use a real temporary repository
            if cmd[1] == "--version":
                return 0, self.version, ""
            self.calls.append(cmd)
            if self.fail_with:
                return 123, "", self.fail_with
            return 0, self.output, ""
        tool.run = fake_run

    def tearDown(self):
        tool.find_oasdiff, tool.run = self.saved
        self.tmp.cleanup()

    def prepare(self):
        return quiet(tool.main, ["prepare", str(self.d / "before.yaml"), str(self.d / "after.yaml"),
                                 "--changelog", str(self.changelog)])

    def check(self):
        return quiet(tool.main, ["check", str(self.changelog)])

    def write(self, changelog=CHANGELOG, review=REVIEW, encoding="utf-8"):
        self.changelog.write_bytes(changelog.encode(encoding))
        tool.review_path(self.changelog).write_bytes(review.encode(encoding))

    def test_prepare_saves_facts(self):
        code, out = self.prepare()
        self.assertEqual(code, 0, out)
        facts = json.loads(tool.facts_path(self.changelog).read_text(encoding="utf-8"))
        self.assertEqual(facts["oasdiff_version"], "1.35.0")
        self.assertEqual(facts["changes"][0]["path"], "/accounts/tokenize")
        self.assertIn("1 API changes", out)

    def test_external_refs_off_by_default(self):
        self.assertEqual(self.prepare()[0], 0)
        self.assertEqual(len(self.calls), 2)
        for cmd in self.calls:
            self.assertIn("--allow-external-refs=false", cmd)
        facts = json.loads(tool.facts_path(self.changelog).read_text(encoding="utf-8"))
        self.assertFalse(facts["external_refs_allowed"])

    def test_external_refs_only_when_asked(self):
        code, out = quiet(tool.main, ["prepare", str(self.d / "before.yaml"), str(self.d / "after.yaml"),
                                      "--changelog", str(self.changelog), "--allow-external-refs"])
        self.assertEqual(code, 0, out)
        for cmd in self.calls:
            self.assertNotIn("--allow-external-refs=false", cmd)
        facts = json.loads(tool.facts_path(self.changelog).read_text(encoding="utf-8"))
        self.assertTrue(facts["external_refs_allowed"])

    def test_external_ref_error_explains_the_option(self):
        self.fail_with = 'Error: failed to load base spec from "a.yaml": encountered disallowed external reference: "s.yaml#/X"'
        code, out = self.prepare()
        self.assertEqual(code, 2)
        self.assertIn("--allow-external-refs", out)
        self.assertIn("trust both specs", out)
        self.assertFalse(tool.facts_path(self.changelog).exists())

    def test_old_oasdiff_is_refused(self):
        self.version = "oasdiff version 1.34.0\n"
        code, out = self.prepare()
        self.assertEqual(code, 2)
        self.assertIn("1.35.0 or later", out)
        self.assertEqual(self.calls, [])

    def test_unknown_oasdiff_version_is_refused(self):
        self.version = "something unexpected\n"
        code, out = self.prepare()
        self.assertEqual(code, 2)
        self.assertIn("Couldn't read the version", out)
        self.assertEqual(self.calls, [])

    def test_doctor_fails_on_old_oasdiff(self):
        self.version = "oasdiff version 1.18.0\n"
        code, out = quiet(tool.main, ["doctor"])
        self.assertEqual(code, 1)
        self.assertIn("too old", out)

    def test_good_output_passes(self):
        self.prepare()
        self.write()
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn("PASS", out)
        self.assertIn("1 open questions", out)

    def test_missing_change_fails(self):
        self.prepare()
        self.write(changelog="## New\n\n- `GET /other`: New endpoint.\n", review=REVIEW.replace("/accounts/tokenize", "/other"))
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("no changelog entry and no review question names /accounts/tokenize", out)

    def test_missing_changelog_fails(self):
        self.prepare()
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("No changelog at", out)

    def test_leak_fails(self):
        self.prepare()
        self.write(changelog=CHANGELOG + "\n## Needs review\n\n- Q\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("Internal section", out)

    def test_windows_1252_fails(self):
        self.prepare()
        self.write(review=REVIEW.replace("When", "“When”"), encoding="cp1252")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("isn't UTF-8", out)

    def test_bad_review_format_fails(self):
        self.prepare()
        self.write(review="Notes\n\n- Q1. Something?\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("Internal", out)

    def test_invented_name_warns(self):
        self.prepare()
        self.write(changelog=CHANGELOG + "- `POST /accounts/tokenize`: Use `verifyMode`.\n")
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn("`verifyMode` is in the changelog but in neither spec", out)

    def test_no_changes_needs_the_sentence(self):
        self.output = "No changes to report\n"
        self.prepare()
        self.write(changelog="## New\n\n", review="Internal: don't publish.\n\n## Questions for Engineering\n\nNo open questions.\n\n## Evidence\n\n- None.\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.write(changelog="No API changes found between these versions.\n",
                   review="Internal: don't publish.\n\n## Questions for Engineering\n\nNo open questions.\n\n## Evidence\n\n- None.\n")
        code, out = self.check()
        self.assertEqual(code, 0, out)

    def test_changed_spec_after_prepare_is_caught(self):
        self.prepare()
        self.write()
        (self.d / "after.yaml").write_text(AFTER + "# edited\n", encoding="utf-8")
        code, out = self.check()
        self.assertEqual(code, 2)
        self.assertIn("Run prepare again", out)

    def test_mention_only_in_evidence_fails(self):
        self.prepare()
        self.write(changelog="## New\n\n- `GET /other`: New endpoint.\n",
                   review=REVIEW.replace("- [ ] Q1. `POST /accounts/tokenize`: When does this take effect?", "No open questions."))
        code, out = self.check()
        self.assertEqual(code, 1)  # the Evidence section doesn't count as coverage
        self.assertIn("no changelog entry", out)

    def test_longer_path_doesnt_count(self):
        self.prepare()
        self.write(changelog="## Breaking changes\n\n- `POST /accounts/tokenize/batch`: Removed.\n",
                   review="Internal: don't publish.\n\n## Questions for Engineering\n\nNo open questions.\n\n## Evidence\n\n- x\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("names /accounts/tokenize", out)

    def test_question_only_warns_but_passes(self):
        self.prepare()
        self.write(changelog="## New\n\n- `GET /other`: New endpoint.\n")
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn("only a question in the review file", out)

    def test_nested_affected_endpoints_count(self):
        self.prepare()
        self.write(changelog="## Breaking changes\n\n- `Account` schema: The `verifyAccount` field changed. Affects:\n  - `POST /accounts/tokenize`\n")
        code, out = self.check()
        self.assertEqual(code, 0, out)

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.repo, check=True, capture_output=True)

    def make_repo(self):
        self.repo = self.d / "repo"
        (self.repo / "api").mkdir(parents=True)
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.com")
        self.git("config", "user.name", "Test")
        spec = self.repo / "api" / "openapi.yaml"
        spec.write_text(BEFORE, encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "-qm", "v1")
        self.git("tag", "v1.0.0")
        spec.write_text(AFTER, encoding="utf-8")
        return spec

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_base_ref_gets_the_base_from_git(self):
        spec = self.make_repo()
        revisions = [str(spec)]
        try:
            revisions.append(os.path.relpath(spec))  # a relative path too, unless it's on another drive
        except ValueError:
            pass
        for revision in revisions:
            code, out = quiet(tool.main, ["prepare", "--base-ref", "v1.0.0", revision, "--changelog", str(self.changelog)])
            self.assertEqual(code, 0, out)
            base = self.changelog.with_name("changelog.base.yaml")
            self.assertEqual(base.read_text(encoding="utf-8"), BEFORE)
            facts = json.loads(tool.facts_path(self.changelog).read_text(encoding="utf-8"))
            self.assertEqual(Path(facts["base"]), base.resolve())

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_base_ref_unknown_tag_fails(self):
        spec = self.make_repo()
        code, out = quiet(tool.main, ["prepare", "--base-ref", "v9.9.9", str(spec), "--changelog", str(self.changelog)])
        self.assertEqual(code, 2)
        self.assertIn("couldn't get api/openapi.yaml at v9.9.9", out)

    def test_base_ref_outside_git_fails(self):
        code, out = quiet(tool.main, ["prepare", "--base-ref", "v1.0.0", str(self.d / "after.yaml"), "--changelog", str(self.changelog)])
        self.assertEqual(code, 2)
        self.assertIn("isn't in a git repository", out)

    def test_swagger2_is_refused(self):
        (self.d / "before.yaml").write_text('swagger: "2.0"\n', encoding="utf-8")
        code, out = self.prepare()
        self.assertEqual(code, 2)
        self.assertIn("Swagger 2.0", out)

    def test_failed_oasdiff_stops(self):
        tool.run = lambda cmd: (0, "oasdiff version 1.35.0", "") if cmd[1] == "--version" else (1, "", "failed to load spec")
        code, out = self.prepare()
        self.assertEqual(code, 2)
        self.assertIn("failed to load spec", out)
        self.assertFalse(tool.facts_path(self.changelog).exists())


@unittest.skipUnless(shutil.which("oasdiff") and (ROOT / "evals" / "work").is_dir(), "needs oasdiff and built cases")
class RealOasdiff(unittest.TestCase):
    """Confirms the parser understands the installed oasdiff's real output."""

    def test_param_required_case(self):
        cases = sorted((ROOT / "evals" / "work").glob("*-03-param-required"))
        self.assertTrue(cases, "no 03-param-required case built")
        case = cases[0]
        answer = json.loads((ROOT / "evals" / "answers" / f"{case.name}.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as d:
            changelog = Path(d) / "changelog.md"
            code, out = quiet(tool.main, ["prepare", str(case / "before.yaml"), str(case / "after.yaml"), "--changelog", str(changelog)])
            self.assertEqual(code, 0, out)
            changes = json.loads(tool.facts_path(changelog).read_text(encoding="utf-8"))["changes"]
        match = [c for c in changes if c["id"] == "request-parameter-became-required"]
        self.assertTrue(match, f"parsed: {changes}")
        self.assertEqual(match[0]["level"], "error")
        self.assertEqual(match[0]["path"], answer["must_mention"][0])


@unittest.skipUnless(shutil.which("oasdiff"), "needs oasdiff")
class RealExternalRefs(unittest.TestCase):
    """Confirms the installed oasdiff refuses a $ref to another file unless asked."""

    SPEC = ("openapi: 3.0.3\ninfo: {title: t, version: '1'}\npaths:\n  /x:\n    get:\n      responses:\n"
            "        '200':\n          description: ok\n          content:\n            application/json:\n"
            "              schema:\n                $ref: 'schemas.yaml#/Thing'\n")

    def test_refused_then_allowed(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            for name in ("before.yaml", "after.yaml"):
                (d / name).write_text(self.SPEC, encoding="utf-8")
            (d / "schemas.yaml").write_text("Thing:\n  type: object\n", encoding="utf-8")
            changelog = d / "changelog.md"
            args = ["prepare", str(d / "before.yaml"), str(d / "after.yaml"), "--changelog", str(changelog)]
            code, out = quiet(tool.main, args)
            self.assertEqual(code, 2, out)
            self.assertIn("--allow-external-refs", out)
            code, out = quiet(tool.main, args + ["--allow-external-refs"])
            self.assertEqual(code, 0, out)


class Claims(unittest.TestCase):
    def kinds(self, line):
        found = tool.claims("## Breaking changes\n\n" + line + "\n")
        return found[0][1] if found else []

    def test_plain_spec_fact_is_not_flagged(self):
        self.assertEqual(self.kinds(CHANGELOG.splitlines()[-1]), [])

    def test_may_be_rejected_is_behavior(self):
        self.assertEqual(self.kinds("- `POST /a`: Now required. Requests without it may now be rejected."), ["behavior"])

    def test_may_alone_is_not_a_date(self):
        self.assertNotIn("date", self.kinds("- `GET /a`: Clients may need to update."))

    def test_real_dates_and_versions(self):
        self.assertIn("date", self.kinds("- `GET /a`: Removed on March 31, 2027."))
        self.assertIn("date", self.kinds("- `GET /a`: Sunset is 2027-03-31."))
        self.assertIn("version", self.kinds("- `GET /a`: Removed in v3."))
        self.assertEqual(self.kinds("- `GET /a`: Deprecated. Removed in May 2027."), ["date"])

    def test_reason_migration_and_response_content(self):
        self.assertEqual(self.kinds("- `GET /a`: Removed because it was slow. Use `GET /b` instead."), ["reason", "migration"])
        self.assertEqual(self.kinds("- `GET /status`: New endpoint. Returns the service status."), ["response content"])

    def test_code_spans_are_ignored(self):
        self.assertEqual(self.kinds("- `GET /v2/errors`: The `willExpire` field is added."), [])

    def test_headings_are_skipped(self):
        self.assertEqual(tool.claims("# Changelog for v1.2.0\n\n## Breaking changes\n"), [])

    def test_command_never_fails(self):
        with tempfile.TemporaryDirectory() as d:
            cl = Path(d) / "changelog.md"
            cl.write_text("## New\n\n- `GET /a`: New endpoint. Returns a list.\n", encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(tool.main(["claims", str(cl)]), 0)
            self.assertIn("Line 3 (response content)", out.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
