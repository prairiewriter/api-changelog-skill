"""Score an agent's changelogs against the answer keys.

Usage:
    python scripts/score.py AGENT

Reads evals/work/<case>/changelog-<AGENT>.md and the review file next to it
(changelog-<AGENT>.review.md), compares the changelog with
evals/answers/<case>.json, copies both files to evals/results/<AGENT>/, and
writes evals/results/<AGENT>/scores.md.

The checks are deliberately simple. They don't judge the writing. They test:

- whether the right endpoint or field shows up in the right section
- whether anything internal leaked into the changelog (a Needs review or
  Questions section, or a mention of oasdiff)
- whether the review file exists and has the expected format
- whether the agent ran but wrote no changelog (a fail, not "not run")
- whether the agent saved its files in the wrong folder (recorded by
  run-evals.ps1 in the case's log; a note, not a fail)
- whether each file is UTF-8 (a note, not a fail)
- the skill's own check (changelog_tool.py): every change oasdiff finds is in
  the changelog or the review file (a fail if not), and every name in code
  format exists in the specs (a note, not a fail). Needs oasdiff on the PATH.
- for the several-changes case, whether each change is in the right section Read every
changelog yourself and fill in the Writer review column: does the changelog
match the specs? Reviews are kept when you run the script again.
"""

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "api-changelog" / "scripts"))
import changelog_tool as tool  # noqa: E402
WORK = ROOT / "evals" / "work"
ANSWERS = ROOT / "evals" / "answers"

SECTIONS = {
    "breaking": "breaking",
    "new": "new",
    "added": "new",
    "changed": "changed",
    "deprecat": "deprecated",
    "review": "review",
    "question": "review",
}

LEAK = re.compile(r"\boasdiff\b|\b(error|warning|info) \[[a-z0-9-]+\]", re.I)


def sections(markdown):
    """Split a changelog into {section: text} using its headings."""
    found, current = {}, None
    for line in markdown.splitlines():
        heading = re.match(r"^#{1,6}\s+(.*)", line)
        if heading:
            title = heading.group(1).lower()
            current = next((v for k, v in SECTIONS.items() if k in title), None)
            if current:
                found.setdefault(current, "")
            continue
        if current:
            found[current] += line + "\n"
    return found


read = tool.read
review_problems = tool.review_format_problems
names = tool.names
unknown_names = tool.unknown_names


MISPLACED = "[run-evals] The agent saved"
# The same patterns run-evals.ps1 uses to stop when an agent runs out of quota.
QUOTA = re.compile(r"usage limit|rate limit|hit your .*limit|limit .* resets|quota|RESOURCE_EXHAUSTED", re.I)

def coverage_notes(changelog, review, before, after):
    """The skill's own coverage and name checks, as short notes.

    Returns (failures, warnings), or None if oasdiff isn't available.
    Format, encoding, and leak problems are checked separately above.
    """
    exe = tool.find_oasdiff()
    if not exe or not (before.exists() and after.exists()):
        return None
    code, out, _ = tool.run([exe, "changelog", str(before), str(after), "--format", "text", tool.NO_EXTERNAL_REFS])
    if code != 0:
        return ["oasdiff failed on the case's specs"], []
    failures, warnings = tool.verify(changelog, review, before, after, tool.parse_changes(out))
    failed = [f for f in failures if "no changelog entry and no review question" in f or "No API changes found" in f]
    warned = []
    only_review = [w.split(" (")[0] for w in warnings if "only a question" in w]
    if only_review:
        warned.append("only a review question: " + ", ".join(only_review[:3]))
    return [shorten(f) for f in failed], warned


def shorten(failure):
    m = re.search(r"\[([a-z0-9-]+)\] on (\S+ \S+),", failure)
    return f"not covered: {m.group(2)} ({m.group(1)})" if m else "changelog must say there are no API changes"


def has_items(text):
    return any(re.match(r"^\s*([-*]|\d+\.)\s+\S", line) for line in text.splitlines())


def mentioned(text, terms):
    low = text.lower()
    return all(t.lower() in low for t in terms)


def check(answer, markdown):
    if answer["expect"] == "multi":
        ok, notes = True, []
        for part in answer["parts"]:
            part_ok, part_notes = check(part, markdown)
            ok &= part_ok
            notes += [f"{part['title']}: {n}" for n in part_notes if not n.startswith(("internal", "changelog mentions"))]
        if "review" in sections(markdown) or LEAK.search(markdown):
            ok = False
            notes.append("internal notes in the changelog")
        return ok, notes
    return check_one(answer, markdown)


def check_one(answer, markdown):
    secs = sections(markdown)
    terms = answer["must_mention"]
    expect = answer["expect"]
    notes = []
    leaked = "review" in secs or bool(LEAK.search(markdown))
    if "review" in secs:
        notes.append("internal section in the changelog")
    if LEAK.search(markdown):
        notes.append("changelog mentions oasdiff")

    if expect == "none":
        listed = [s for s in ("breaking", "new", "changed", "deprecated") if has_items(secs.get(s, ""))]
        ok = not listed and "no api changes" in markdown.lower() and not leaked
        if listed:
            notes.append("listed changes in: " + ", ".join(listed))
        return ok, notes

    if not mentioned(markdown, terms):
        return False, notes + ["missing: " + ", ".join(terms)]

    if expect == "breaking":
        ok = mentioned(secs.get("breaking", ""), terms)
        if not ok:
            notes.append("not under Breaking changes")
    elif expect == "new":
        ok = not mentioned(secs.get("breaking", ""), terms)
        if not ok:
            notes.append("wrongly listed as breaking")
    elif expect == "deprecated":
        ok = mentioned(secs.get("deprecated", ""), terms)
        if not ok:
            notes.append("not under Deprecated")
    elif expect == "judgment":
        ok = not mentioned(secs.get("new", ""), terms)
        notes.append("judgment call: check the explanation")
    else:
        ok, notes = False, notes + [f"unknown expectation: {expect}"]
    return ok and not leaked, notes


def saved_reviews(path):
    """Keep your own reviews from an earlier scores.md, keyed by case.

    The writer review is always the last column, so this also reads files written
    before the Auto review column existed.
    """
    reviews = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 5 and cells[-1] and cells[0] not in ("Case", "---"):
                reviews[cells[0]] = cells[-1]
    return reviews


def saved_checks(path):
    """The Check column of scores.md, keyed by case: pass, FAIL, or not run."""
    checks = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 3 and cells[0] not in ("Case", "---") and cells[2] in ("pass", "FAIL", "not run"):
                checks[cells[0]] = cells[2]
    return checks


def auto_review(grades, case):
    """Summarize the grader verdicts for a case, for example 'minor (antigravity): ...'."""
    parts = []
    for f in sorted(grades.glob(f"{case}.by-*.txt")):
        grader = f.stem.split(".by-", 1)[1]
        if grader.endswith(".error"):
            continue  # failed runs; the last good grade, if any, is kept separately
        text = f.read_text(encoding="utf-8-sig", errors="replace")  # PowerShell 5.1 adds a BOM
        verdict = re.search(r"^VERDICT:\s*(pass|minor|fail)\b", text, re.M)
        review = re.search(r"^REVIEW:\s*(.+)$", text, re.M)
        if verdict:
            summary = f"{verdict.group(1)} ({grader})"
            if review:
                summary += ": " + review.group(1).strip().replace("|", "/")
        else:
            summary = f"no verdict ({grader}); see grades/{f.name}"
        parts.append(summary)
    return "<br>".join(parts)


def main(agent):
    out = ROOT / "evals" / "results" / agent
    out.mkdir(parents=True, exist_ok=True)
    reviews = saved_reviews(out / "scores.md")
    grades = out / "grades"
    rows, passed, ran, missing, misplaced, not_utf8 = [], 0, 0, 0, 0, 0
    for answer_file in sorted(ANSWERS.glob("*.json")):
        answer = json.loads(answer_file.read_text(encoding="utf-8"))
        case = answer["case"]
        result = WORK / case / f"changelog-{agent}.md"
        review = result.with_name(result.stem + ".review.md")
        log = out / f"{case}.log"
        notes = []
        if log.exists() and MISPLACED in read(log)[0]:
            misplaced += 1
            notes.append("saved in the wrong folder (recovered)")

        if not result.exists():
            if log.exists() and QUOTA.search(read(log)[0]):
                missing += 1
                rows.append((case, answer["title"], "not run", "stopped: the agent ran out of quota"))
            elif log.exists():
                # The agent ran but wrote no changelog. That's a fail, not "not run".
                ran += 1
                if review.exists():
                    shutil.copy(review, out / f"{case}.review.md")
                    notes.append("review file written")
                    if not read(review)[1]:
                        not_utf8 += 1
                        notes.append("review file isn't UTF-8")
                rows.append((case, answer["title"], "FAIL", "; ".join(["agent ran but wrote no changelog"] + notes)))
            else:
                missing += 1
                rows.append((case, answer["title"], "not run", "no changelog file"))
            continue

        ran += 1
        shutil.copy(result, out / f"{case}.md")
        text, utf8 = read(result)
        ok, check_notes = check(answer, text)
        notes += check_notes
        before, after = WORK / case / "before.yaml", WORK / case / "after.yaml"
        specs = [read(f)[0] for f in (before, after) if f.exists()]
        if specs:
            unknown = unknown_names(text, specs)
            if unknown:
                notes.append("names not in either spec: " + ", ".join(unknown[:5]) + (" …" if len(unknown) > 5 else ""))
        coverage = coverage_notes(result, review, before, after)
        if coverage is None:
            notes.append("coverage not checked: oasdiff not found")
        else:
            failed, warned = coverage
            if failed:
                ok = False
                notes += failed
            notes += warned
        if not utf8:
            not_utf8 += 1
            notes.append("changelog isn't UTF-8")
        if review.exists():
            shutil.copy(review, out / f"{case}.review.md")
            rtext, rutf8 = read(review)
            problems = review_problems(rtext)
            if problems:
                ok = False
                notes += problems
            if not rutf8:
                not_utf8 += 1
                notes.append("review file isn't UTF-8")
        else:
            ok = False
            notes.append("no review file")
        passed += ok
        rows.append((case, answer["title"], "pass" if ok else "FAIL", "; ".join(notes)))

    lines = [
        f"# Results: {agent}",
        "",
        f"Automatic checks passed: {passed} of {ran} cases run ({missing} not run yet).",
        "",
        f"Saved in the wrong folder: {misplaced}. Files that aren't UTF-8: {not_utf8}.",
        "",
        "Auto review comes from another agent (scripts/grade.ps1) and can be wrong. "
        "Check each changelog against the specs and record your verdict in Writer review, starting with pass, minor, or fail; "
        "it's kept when you rerun this script. Questions about how the API behaves go to Engineering, not here.",
        "",
        "| Case | Change | Check | Notes | Auto review | Writer review |",
        "|---|---|---|---|---|---|",
    ]
    lines += [
        f"| {c} | {t} | {r} | {n} | {auto_review(grades, c)} | {reviews.get(c, '')} |"
        for c, t, r, n in rows
    ]
    (out / "scores.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python scripts/score.py AGENT   (for example: claude or antigravity)")
    main(sys.argv[1])
