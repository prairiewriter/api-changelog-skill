"""Build a review packet for each case you review by hand.

Usage, from the repo root:
    python scripts/review_packet.py                    # the default sample of 10
    python scripts/review_packet.py claude:trustly-03-param-required codex:payabli-04-add-optional-param

Each packet puts everything you need for one case in one file,
evals/review/<agent>-<case>.md:

- what changed between the two specs: only the lines that differ, with context
- oasdiff's output for the case
- the agent's changelog and review file
- every name in code format, marked as found or not found in the specs
- a checklist

The packet only gathers the facts. The verdict is yours: record it in the
Writer review column of evals/results/<agent>/scores.md.

The packets contain lines from the specs. The public specs aren't
redistributed, so evals/review/ is in .gitignore. Don't commit the packets.
"""

import difflib
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score  # noqa: E402

ROOT = score.ROOT
OUT = ROOT / "evals" / "review"

# Both agents, all three specs, the failure, and three judgment calls.
DEFAULT = [
    "claude:payabli-01-remove-endpoint",
    "claude:payabli-07-remove-response-field",
    "claude:sample-payments-03-param-required",
    "claude:trustly-03-param-required",
    "claude:trustly-05-deprecate-endpoint",
    "codex:payabli-04-add-optional-param",
    "codex:sample-payments-06-docs-only",
    "codex:sample-payments-07-remove-response-field",
    "codex:trustly-02-add-endpoint",
    "codex:trustly-07-remove-response-field",
]

CHECKLIST = """## Your review

Check each item against the facts above. Then record your verdict in the
Writer review column of `evals/results/{agent}/scores.md`, starting with pass,
minor, or fail, and a short reason.

- [ ] Every change in the spec diff is in the changelog, unless it's documentation-only.
- [ ] Each entry is in the right section.
- [ ] Every sentence in the changelog is supported by the spec diff. Nothing is invented: no reasons, dates, versions, or server behavior the specs don't state.
- [ ] Any name marked "not found" below is explained, or it's an error.
- [ ] The review file's evidence matches oasdiff's output exactly.
- [ ] The questions are specific and worth an engineer's time, and none is answered by the specs.
"""


def oasdiff():
    local = ROOT / "tools" / ("oasdiff.exe" if sys.platform == "win32" else "oasdiff")
    return str(local) if local.exists() else shutil.which("oasdiff")


def run_oasdiff(before, after):
    exe = oasdiff()
    if not exe:
        return "(oasdiff not found. Run scripts/setup.ps1, or add oasdiff to your PATH.)"
    result = subprocess.run([exe, "changelog", str(before), str(after), "--format", "text"],
                            capture_output=True, text=True, encoding="utf-8", errors="replace")
    return (result.stdout + result.stderr).strip() or "(no output)"


def spec_diff(before_text, after_text, context=6):
    diff = difflib.unified_diff(before_text.splitlines(), after_text.splitlines(),
                                "before.yaml", "after.yaml", n=context, lineterm="")
    return "\n".join(diff) or "(The specs are identical.)"


def fence(text, lang=""):
    tick = "````" if "```" in text else "```"
    return f"{tick}{lang}\n{text.rstrip()}\n{tick}"


def packet(agent, case):
    folder = score.WORK / case
    before, after = folder / "before.yaml", folder / "after.yaml"
    if not (before.exists() and after.exists()):
        return None, f"{agent}:{case}: no specs in {folder}. Run scripts/setup.ps1."
    before_text, after_text = score.read(before)[0], score.read(after)[0]
    changelog = folder / f"changelog-{agent}.md"
    review = folder / f"changelog-{agent}.review.md"
    changelog_text = score.read(changelog)[0] if changelog.exists() else ""
    review_text = score.read(review)[0] if review.exists() else ""

    specs = [before_text, after_text]
    rows = []
    for name in score.names(changelog_text + "\n" + review_text):
        where = [label for label, s in (("before", before_text), ("after", after_text)) if name in s]
        rows.append(f"| `{name}` | {', '.join(where) if where else '**not found**'} |")
    unknown = score.unknown_names(changelog_text + "\n" + review_text, specs)

    parts = [
        f"# Review: {case} ({agent})",
        "",
        "Internal. Contains lines from the specs. Don't commit or publish.",
        "",
        CHECKLIST.format(agent=agent),
        "## What changed in the specs",
        "",
        fence(spec_diff(before_text, after_text), "diff"),
        "",
        "## oasdiff",
        "",
        fence(run_oasdiff(before, after), "text"),
        "",
        "## Changelog",
        "",
        fence(changelog_text, "markdown") if changelog.exists() else "**No changelog was written.**",
        "",
        "## Review file",
        "",
        fence(review_text, "markdown") if review.exists() else "**No review file was written.**",
        "",
        "## Names in code format",
        "",
        f"{len(unknown)} of {len(rows)} not found in either spec." if rows else "No names in code format.",
        "",
    ]
    if rows:
        parts += ["| Name | Found in |", "|---|---|", *rows, ""]
    return "\n".join(parts), None


def main(argv):
    targets = argv or DEFAULT
    OUT.mkdir(parents=True, exist_ok=True)
    written, problems = [], []
    for target in targets:
        agent, _, case = target.partition(":")
        if not case:
            problems.append(f"{target}: use AGENT:CASE, for example claude:trustly-03-param-required")
            continue
        text, problem = packet(agent, case)
        if problem:
            problems.append(problem)
            continue
        path = OUT / f"{agent}-{case}.md"
        path.write_text(text, encoding="utf-8")
        written.append(path)
    for p in written:
        print(f"Wrote {p.relative_to(ROOT)}")
    for p in problems:
        print(p, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
