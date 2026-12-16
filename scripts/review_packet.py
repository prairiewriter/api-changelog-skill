"""Build a review packet for each case you review by hand, and collect your verdicts.

Usage, from the repo root:
    python scripts/review_packet.py                  # the default sample of 6
    python scripts/review_packet.py claude:trustly-03-param-required codex:payabli-04-add-optional-param
    python scripts/review_packet.py --collect        # copy your verdicts into scores.md

Each packet, evals/review/<agent>-<case>.md, is laid out so you can review
it from top to bottom without scrolling back and forth:

1. Three questions to answer, and a Verdict line to fill in.
2. What the scripts already checked: coverage, names, evidence, and leaks.
   You don't need to check those again.
3. The sentences to check: the lines that make a claim a spec rarely
   states, such as how the server behaves.
4. Each change oasdiff found, followed by what the changelog says about it.
5. Changelog entries that match no change, which may be invented.
6. The full changelog, review file, oasdiff output, and spec diff, folded
   away for reference.

Write your verdict on the packet's Verdict line, starting with pass, minor,
or fail, then run --collect. It copies each verdict into the Writer review
column of evals/results/<agent>/scores.md, so you don't edit the table by hand.

The packets contain lines from the specs. The public specs aren't
redistributed, so evals/review/ is in .gitignore. Don't commit the packets.
"""

import difflib
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score  # noqa: E402

tool = score.tool
ROOT = score.ROOT
OUT = ROOT / "evals" / "review"
RESULTS = ROOT / "evals" / "results"

# One of each kind of change, both agents, all three specs, and both kinds of
# several-changes case, the closest to a real release.
DEFAULT = [
    "codex:sample-payments-06-docs-only",
    "claude:payabli-01-remove-endpoint",
    "claude:trustly-03-param-required",
    "codex:trustly-07-remove-response-field",
    "claude:sample-payments-08-several-changes",
    "codex:trustly-08-several-changes",
]

VERDICT_LINE = re.compile(r"^Verdict:[ \t]*(.*)$", re.M)
VERDICT = re.compile(r"^(pass|minor|fail)\b", re.I)
EVIDENCE = re.compile(r"\b(error|warning|info)\s+\[([a-z0-9-]+)\]")

QUESTIONS = """## Your review

Answer three questions. The sections below are in the order you need them.

1. **Is every change in the changelog?** See "Each change" below.
2. **Is each change in the right section?** The style guide's rule: anything
   that can break an existing client goes under Breaking changes.
3. **Does any sentence say something the specs don't?** Start with
   "Sentences to check", then skim the rest of each entry.

Then fill in the Verdict line, and run `python scripts/review_packet.py --collect`.

- **pass**: all three answers are fine.
- **minor**: something small is off, such as wording, or a phrase that
  goes a little beyond the spec without misleading anyone.
- **fail**: a change is missing or in the wrong section, or a sentence
  states something a reader could act on that the specs don't support.

Verdict:
"""


def oasdiff():
    local = ROOT / "tools" / ("oasdiff.exe" if sys.platform == "win32" else "oasdiff")
    return str(local) if local.exists() else shutil.which("oasdiff")


def run_oasdiff(before, after):
    """Return (output, ok)."""
    exe = oasdiff()
    if not exe:
        return "(oasdiff not found. Run scripts/setup.ps1, or add oasdiff to your PATH.)", False
    result = subprocess.run([exe, "changelog", str(before), str(after), "--format", "text", tool.NO_EXTERNAL_REFS],
                            capture_output=True, text=True, encoding="utf-8", errors="replace")
    return (result.stdout + result.stderr).strip() or "(no output)", result.returncode == 0


def spec_diff(before_text, after_text, context=6):
    diff = difflib.unified_diff(before_text.splitlines(), after_text.splitlines(),
                                "before.yaml", "after.yaml", n=context, lineterm="")
    return "\n".join(diff) or "(The specs are identical.)"


def fence(text, lang=""):
    tick = "````" if "```" in text else "```"
    return f"{tick}{lang}\n{text.rstrip()}\n{tick}"


def folded(summary, body):
    """A section that's closed until you open it, in VS Code's preview and on GitHub."""
    return f"<details>\n<summary>{summary}</summary>\n\n{body}\n\n</details>\n"


def entries_by_section(changelog_text):
    """[(section title, entry text)] for every top-level list item, with its nested lines."""
    found, section, current = [], None, None
    for line in changelog_text.splitlines():
        h = tool.HEADING.match(line)
        if h:
            section, current = h.group(1).strip(), None
            continue
        m = tool.ITEM.match(line)
        if m and not m.group(1) and section:
            current = [m.group(2)]
            found.append((section, current))
        elif current is not None and line.strip():
            current.append(line.strip())
    return [(s, " ".join(parts)) for s, parts in found]


def evidence_problems(review_text, changes):
    """Compare the levels and rule IDs that the review file cites with oasdiff's own."""
    actual = {(c["level"], c["id"]) for c in changes}
    levels = {c["id"]: c["level"] for c in changes}
    problems = []
    for level, rule in dict.fromkeys(EVIDENCE.findall(review_text)):
        if (level, rule) in actual:
            continue
        if rule in levels:
            problems.append(f"The review file cites `{level} [{rule}]`, but oasdiff rated it `{levels[rule]}`.")
        else:
            problems.append(f"The review file cites `{level} [{rule}]`, which isn't in oasdiff's output.")
    return problems


def scripted_checks(changelog, review, before, after, changes, review_text, oasdiff_ok):
    """The checks a person doesn't need to repeat, as Markdown lines."""
    if not oasdiff_ok:
        return ["- **Not run**: oasdiff didn't run, so the scripts couldn't check this case. Review it by hand."]
    failures, warnings = tool.verify(changelog, review, before, after, changes)
    evidence = evidence_problems(review_text, changes)
    lines = []
    lines.append("- **Coverage, leaks, and format**: " + ("passed." if not failures else "problems found:"))
    lines += [f"  - {f}" for f in failures]
    names = [w for w in warnings if "in neither spec" in w]
    other = [w for w in warnings if w not in names]
    lines.append("- **Names in code format**: " + ("all found in the specs." if not names else "some aren't in either spec:"))
    lines += [f"  - {w}" for w in names]
    lines.append("- **Evidence in the review file**: " + ("matches oasdiff." if not evidence else "doesn't match oasdiff:"))
    lines += [f"  - {e}" for e in evidence]
    lines += [f"- {w}" for w in other]
    return lines


QUOTED = re.compile(r"[`'\"]([^`'\"]+)[`'\"]")
GENERIC = {"query", "header", "path", "cookie", "body"}


def related(change, entries):
    """The entries about this change: those that name its endpoint, narrowed to
    those that also name the parameter or field oasdiff mentions, or else to
    those whose target is the endpoint itself."""
    pattern = tool.path_pattern(change["path"])
    on_path = [(s, e) for s, e in entries if pattern.search(e)]
    names = {q.split("/")[-1] for q in QUOTED.findall(change["detail"])
             if q.lower() not in GENERIC and not q.isdigit()}
    target = f"`{change['method']} {change['path']}`"

    def same_method(found):
        exact = [(s, e) for s, e in found if target in e]
        return exact or found

    by_name = [(s, e) for s, e in on_path if any(re.search(r"`" + re.escape(n) + r"`", e) for n in names)]
    if by_name:
        return same_method(by_name)
    by_target = [(s, e) for s, e in on_path if e.startswith(target)]
    return by_target or same_method(on_path)


def per_change(changes, entries, changelog_text):
    api = [c for c in changes if c["path"]]
    lines = []
    if not api:
        lines.append("oasdiff found no API changes, so the changelog should say so and list nothing. The changelog says:\n")
        lines.append(fence(changelog_text, "markdown"))
        lines.append("")
    for n, c in enumerate(api, 1):
        lines.append(f"### {n}. `{c['method']} {c['path']}`: {c['level']} [{c['id']}]\n")
        if c["detail"]:
            lines.append(f"oasdiff: {c['detail']}\n")
        matched = related(c, entries)
        if matched:
            lines.append("The changelog says:\n")
            lines += [f"- **{s}**: {e}" for s, e in matched]
        else:
            lines.append("**The changelog has no entry for this change.** Check the review file's questions.")
        lines.append("")
    notes = [c for c in changes if not c["path"]]
    if notes:
        lines.append("### Other oasdiff notes\n")
        lines.append("These aren't API changes, so the changelog doesn't need them:\n")
        lines += [f"- {c['level']} [{c['id']}]: {c['detail']}" for c in notes]
        lines.append("")
    return lines


def unmatched(changes, entries):
    patterns = [tool.path_pattern(c["path"]) for c in changes if c["path"]]
    return [(s, e) for s, e in entries
            if any(k in s.lower() for k in tool.ENTRY_SECTIONS) and not any(p.search(e) for p in patterns)]


def packet(agent, case):
    folder = score.WORK / case
    before, after = folder / "before.yaml", folder / "after.yaml"
    if not (before.exists() and after.exists()):
        return None, f"{agent}:{case}: no specs in {folder}. Run scripts/setup.ps1."
    changelog = folder / f"changelog-{agent}.md"
    review = folder / f"changelog-{agent}.review.md"
    if not changelog.exists():
        return None, f"{agent}:{case}: no changelog at {changelog}."
    before_text, after_text = score.read(before)[0], score.read(after)[0]
    changelog_text = score.read(changelog)[0]
    review_text = score.read(review)[0] if review.exists() else ""
    oasdiff_text, oasdiff_ok = run_oasdiff(before, after)
    changes = tool.parse_changes(oasdiff_text) if oasdiff_ok else []
    entries = entries_by_section(changelog_text)

    parts = [
        f"# Review: {case} ({agent})",
        "",
        "Internal. Contains lines from the specs. Don't commit or publish.",
        "",
        QUESTIONS,
        "## Already checked by the scripts",
        "",
        "You don't need to check these again.",
        "",
        *scripted_checks(changelog, review, before, after, changes, review_text, oasdiff_ok),
        "",
        "## Sentences to check",
        "",
    ]
    claims = tool.claims(changelog_text)
    if claims:
        parts.append("These lines make a claim that a spec rarely states. Each is fine only if the spec diff below supports it.\n")
        parts += [f"- Line {n} ({', '.join(kinds)}): {text}" for n, kinds, text in claims]
    else:
        parts.append("No line makes a claim about behavior, response content, reasons, migration, dates, or versions.")
    parts += ["", "## Each change", "", *per_change(changes, entries, changelog_text)]

    extra = unmatched(changes, entries) if oasdiff_ok else []
    if extra:
        parts += ["## Entries that match no change", "",
                  "These entries name no endpoint that oasdiff reported. Check that they aren't invented.", ""]
        parts += [f"- **{s}**: {e}" for s, e in extra]
        parts.append("")

    parts += [
        "## For reference",
        "",
        folded("The full changelog", fence(changelog_text, "markdown")),
        folded("The review file", fence(review_text, "markdown") if review.exists() else "**No review file was written.**"),
        folded("oasdiff's output", fence(oasdiff_text, "text")),
        folded("The spec diff", fence(spec_diff(before_text, after_text), "diff")),
    ]
    return "\n".join(parts), None


# --- collecting verdicts ----------------------------------------------------

def set_review(scores_text, case, verdict):
    """Return scores.md with the Writer review cell of the case's row replaced, or None if there's no row."""
    out, done = [], False
    for line in scores_text.splitlines():
        cells = line.strip().strip("|").split("|")
        if not done and len(cells) >= 5 and cells[0].strip() == case:
            cells[-1] = f" {verdict} "
            line = "|" + "|".join(cells) + "|"
            done = True
        out.append(line)
    return ("\n".join(out) + ("\n" if scores_text.endswith("\n") else "")) if done else None


def collect():
    if not OUT.is_dir():
        print("No packets in evals/review/. Build them first.", file=sys.stderr)
        return 1
    copied, problems, blank = 0, [], 0
    for p in sorted(OUT.glob("*.md")):
        agent, _, case = p.stem.partition("-")
        m = VERDICT_LINE.search(p.read_text(encoding="utf-8"))
        verdict = m.group(1).strip() if m else ""
        if not verdict:
            blank += 1
            continue
        if not VERDICT.match(verdict):
            problems.append(f"{p.name}: start the verdict with pass, minor, or fail.")
            continue
        verdict = verdict.replace("|", "/")
        scores = RESULTS / agent / "scores.md"
        if not scores.is_file():
            problems.append(f"{p.name}: no {scores.relative_to(ROOT)}. Run scripts/score.py {agent} first.")
            continue
        updated = set_review(scores.read_text(encoding="utf-8"), case, verdict)
        if updated is None:
            problems.append(f"{p.name}: no row for {case} in {scores.relative_to(ROOT)}.")
            continue
        scores.write_text(updated, encoding="utf-8")
        copied += 1
        print(f"{agent}:{case}: {verdict}")
    print(f"\nCopied {copied} {'verdict' if copied == 1 else 'verdicts'} into scores.md. Packets with no verdict yet: {blank}.")
    for line in problems:
        print(line, file=sys.stderr)
    if copied:
        print("To update the report, run: python scripts/report.py")
    return 1 if problems else 0


def main(argv):
    if argv == ["--collect"]:
        return collect()
    targets = argv or DEFAULT
    OUT.mkdir(parents=True, exist_ok=True)
    written, problems = [], []
    for target in targets:
        agent, _, case = target.partition(":")
        if not case:
            problems.append(f"{target}: use AGENT:CASE, for example claude:trustly-03-param-required")
            continue
        path = OUT / f"{agent}-{case}.md"
        old = path.read_text(encoding="utf-8") if path.exists() else ""
        m = VERDICT_LINE.search(old)
        if m and m.group(1).strip():
            problems.append(f"{path.relative_to(ROOT)} already has a verdict. Not rebuilt; delete it to start over.")
            continue
        text, problem = packet(agent, case)
        if problem:
            problems.append(problem)
            continue
        path.write_text(text, encoding="utf-8")
        written.append(path)
    for p in written:
        print(f"Wrote {p.relative_to(ROOT)}")
    for p in problems:
        print(p, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
