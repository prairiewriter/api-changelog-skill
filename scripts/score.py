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
- whether each file is UTF-8 (a note, not a fail) Read every
changelog yourself and fill in the Writer review column: does the changelog
match the specs? Reviews are kept when you run the script again.
"""

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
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


def read(path):
    """Return (text, is_utf8). Falls back to Windows-1252, which some agents
    write on Windows, so a file in the wrong encoding is reported, not fatal."""
    data = path.read_bytes()
    try:
        return data.decode("utf-8-sig"), True
    except UnicodeDecodeError:
        return data.decode("cp1252", errors="replace"), False


def review_problems(text):
    """Format problems in a review file. See the style guide's Review file section."""
    problems = []
    lines = text.lstrip().splitlines()
    if not lines or not lines[0].startswith("Internal"):
        problems.append("review file doesn't start with the Internal line")
    headings = [l.lower() for l in lines if re.match(r"^#{1,6}\s", l)]
    if not any("question" in h for h in headings):
        problems.append("review file has no Questions heading")
    if not any("evidence" in h for h in headings):
        problems.append("review file has no Evidence heading")
    return problems


MISPLACED = "[run-evals] The agent saved"


def has_items(text):
    return any(re.match(r"^\s*([-*]|\d+\.)\s+\S", line) for line in text.splitlines())


def mentioned(text, terms):
    low = text.lower()
    return all(t.lower() in low for t in terms)


def check(answer, markdown):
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
            if log.exists():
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
