"""Build the eval report, evals/REPORT.md, from the results folder.

Usage:
    python scripts/report.py

For every agent folder in evals/results/ that has a scores.md, the script reads:

- the automatic checks, rerun with the rules in score.py,
- the grades that other agents gave, in grades/<case>.by-<grader>.txt,
- the writer reviews, from the last column of scores.md.

It adds evals/findings.md, which is written by hand, and saves evals/REPORT.md.
Run score.py for each agent first, so that scores.md and the copied changelogs
are current. Run this script again whenever you add reviews or grades.

To record your own verdict, start a writer review with pass, minor, or fail,
for example "minor: past tense". The report then uses your verdict instead of
the graders' verdicts.
"""

import datetime
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score  # noqa: E402  (reuses the automatic checks and the review reader)

ROOT = score.ROOT
WORK = score.WORK
ANSWERS = score.ANSWERS
RESULTS = ROOT / "evals" / "results"
FINDINGS = ROOT / "evals" / "findings.md"
OUT = ROOT / "evals" / "REPORT.md"

# Display names. Folder names are used for anything not listed.
AGENT_NAMES = {"claude": "Claude Code", "codex": "Codex CLI", "antigravity": "Antigravity CLI"}

DOT = {"green": "🟢", "yellow": "🟡", "red": "🔴", "none": "⚪"}
COLOR_NAMES = {"green": "Green", "yellow": "Yellow", "red": "Red", "none": "Not graded"}
COLOR = {"pass": "green", "minor": "yellow", "fail": "red"}
RANK = {"pass": 0, "minor": 1, "fail": 2}
GREEN_SHARE = 0.9  # an agent is green when at least this share of its cases are green


def name(agent):
    return AGENT_NAMES.get(agent, agent)


def color(c):
    return f"{DOT[c]} {COLOR_NAMES[c]}"


def cell(text):
    return (text or "").replace("|", "/").replace("\n", " ").strip()


def grader_verdicts(agent, case):
    """{grader: (verdict, review sentence)} for one case."""
    found = {}
    for f in sorted((RESULTS / agent / "grades").glob(f"{case}.by-*.txt")):
        grader = f.name[len(case) + len(".by-"):-len(".txt")]
        if grader.endswith(".error"):
            continue
        text = f.read_text(encoding="utf-8-sig", errors="replace")
        verdict = re.search(r"^VERDICT:\s*(pass|minor|fail)\b", text, re.M)
        review = re.search(r"^REVIEW:\s*(.+)$", text, re.M)
        if verdict:
            found[grader] = (verdict.group(1), review.group(1).strip() if review else "")
    return found


def human_verdict(review):
    m = re.match(r"\s*(pass|minor|fail)\b", review or "", re.I)
    return m.group(1).lower() if m else None


def load(agent):
    """One row for each case."""
    reviews = score.saved_reviews(RESULTS / agent / "scores.md")
    rows = []
    for answer_file in sorted(ANSWERS.glob("*.json")):
        answer = json.loads(answer_file.read_text(encoding="utf-8"))
        case = answer["case"]
        changelog = WORK / case / f"changelog-{agent}.md"
        row = {
            "case": case,
            "title": answer["title"],
            "grades": grader_verdicts(agent, case),
            "review": reviews.get(case, ""),
        }
        if not changelog.exists():
            row["check"] = "not run"
        else:
            ok, _ = score.check(answer, changelog.read_text(encoding="utf-8-sig"))
            row["check"] = "pass" if ok else "FAIL"
        row["human"] = human_verdict(row["review"])
        if row["check"] != "pass":
            row["result"] = "red"
        elif row["human"]:
            row["result"] = COLOR[row["human"]]
        elif row["grades"]:
            worst = max((v for v, _ in row["grades"].values()), key=RANK.get)
            row["result"] = COLOR[worst]
        else:
            row["result"] = "none"
        rows.append(row)
    return rows


def agent_result(rows):
    colors = [r["result"] for r in rows]
    if "red" in colors:
        return "red"
    if colors.count("green") >= GREEN_SHARE * len(colors):
        return "green"
    return "yellow"


def main():
    agents = sorted(d.name for d in RESULTS.iterdir() if (d / "scores.md").exists())
    if not agents:
        sys.exit("No results yet. Run scripts/run-evals.ps1 and scripts/score.py first.")
    data = {a: load(a) for a in agents}
    result = {a: agent_result(data[a]) for a in agents}
    overall = max(result.values(), key=["green", "yellow", "red"].index)
    cases = len(next(iter(data.values())))
    agent_list = ", ".join(name(a) for a in agents)

    L = [
        "# Eval report: api-changelog skill",
        "",
        f"This report shows how the api-changelog skill performed in {len(agents)} agents ({agent_list}), "
        f"on {cases} test cases each. Each case makes one controlled change to an OpenAPI spec. For what the skill "
        "does and how to use it, see the [README](../README.md). For the test cases and how to run them, see the "
        "[evals README](README.md).",
        "",
        f"The `scripts/report.py` script generated this report on {datetime.date.today():%B %d, %Y}.",
        "",
        "## Summary",
        "",
        f"The overall result is {color(overall)}. The result grades how the skill performed in testing, not the "
        "quality of the APIs whose specs were used.",
        "",
        "The following table shows the result for each agent:",
        "",
        "| Agent that wrote the changelogs | Result | Automatic checks passed | Graded by | Pass | Minor | Fail |",
        "|---|---|---|---|---|---|---|",
    ]
    for a in agents:
        rows = data[a]
        passed = sum(r["check"] == "pass" for r in rows)
        graders = sorted({name(g) for r in rows for g in r["grades"]})
        counts = {v: sum(any(gv == v for gv, _ in r["grades"].values()) for r in rows) for v in RANK}
        L.append(
            f"| {name(a)} | {color(result[a])} | {passed} of {len(rows)} | {', '.join(graders) or 'None'} "
            f"| {counts['pass']} | {counts['minor']} | {counts['fail']} |"
        )
    L += [
        "",
        "The Pass, Minor, and Fail columns count the cases where a grader gave that verdict. "
        "A case that two graders graded can count in two columns.",
        "",
        "### How results are assigned",
        "",
        "Each changelog was checked in three ways. An automatic check confirms that the change is in the right "
        "section. A second agent grades the changelog against the specs and gives a verdict, so that no agent grades "
        "its own work. The graders' verdicts were then checked against the specs, as described in the "
        "[Findings](#findings) section.",
        "",
        "Each changelog gets one of these results:",
        "",
        f"- {color('green')}: the automatic check passed, and the verdict is pass.",
        f"- {color('yellow')}: the automatic check passed, but the verdict is minor, which means publishable "
        "after light edits.",
        f"- {color('red')}: the automatic check failed, the case didn't run, or the verdict is fail.",
        f"- {color('none')}: the automatic check passed, but no one has graded the case yet.",
        "",
        "If a case has a writer review, the verdict is the writer's. Otherwise, it's the verdict of the strictest "
        f"grader. An agent's result is green when at least {GREEN_SHARE:.0%} of its cases are green, red when any "
        "case is red, and yellow otherwise. The overall result is the worst result of any agent.",
        "",
        "## Results by case",
        "",
        "The following sections list the result for every case, by the agent that wrote the changelog. "
        "To read a changelog, select its case name.",
        "",
    ]
    for a in agents:
        L += [
            f"### Changelogs written by {name(a)}",
            "",
            f"The result for {name(a)} is {color(result[a])}.",
            "",
            "| Case | Change | Automatic check | Grader verdicts | Writer review | Result |",
            "|---|---|---|---|---|---|",
        ]
        for r in data[a]:
            grades = "<br>".join(f"{v} ({name(g)}): {cell(s)}" for g, (v, s) in r["grades"].items()) or "Not graded"
            case = r["case"]
            link = f"[`{case}`](results/{a}/{case}.md)" if (RESULTS / a / f"{case}.md").exists() else f"`{case}`"
            L.append(f"| {link} | {r['title']} | {r['check']} | {grades} | {cell(r['review'])} | {DOT[r['result']]} |")
        L.append("")

    # Where a writer and a grader both judged a case, how often they agree.
    pairs = [
        (g, r["human"] == v)
        for a in agents for r in data[a] if r["human"]
        for g, (v, _) in r["grades"].items()
    ]
    if pairs:
        L += [
            "### Graders compared with writer reviews",
            "",
            "The following table shows how often each grader agreed with the writer reviews:",
            "",
            "| Grader | Cases that both judged | Same verdict |",
            "|---|---|---|",
        ]
        for g in sorted({g for g, _ in pairs}):
            mine = [same for gg, same in pairs if gg == g]
            L.append(f"| {name(g)} | {len(mine)} | {sum(mine)} |")
        L.append("")

    if FINDINGS.exists():
        L += [FINDINGS.read_text(encoding="utf-8-sig").strip(), ""]

    L += [
        "## Limitations",
        "",
        "The evals have these limitations:",
        "",
        "- **One change for each case**: real releases bundle many changes. For the skill's output on a release with "
        "several changes, see the [sample changelog](../examples/sample-release/README.md).",
        "- **One run for each case**: agents and graders don't give the same answer every time, and a single run "
        "can't show how much they vary.",
        "- **Graders that disagree**: different graders apply different standards, so their verdicts can't rank the "
        "agents that wrote the changelogs.",
        "- **Free plans**: every run used free or included plans, which limited how many runs and graders were "
        "possible.",
        "- **Windows only**: the scripts are written in PowerShell, and the agents ran on Windows.",
        "- **This project's style guide**: the changelog style is one team's preferences. Another team would change "
        "it, and the grades would change with it.",
        "",
    ]
    OUT.write_text("\n".join(L), encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)}. Overall: {overall}.")
    for a in agents:
        print(f"  {a}: {result[a]}")


if __name__ == "__main__":
    main()
