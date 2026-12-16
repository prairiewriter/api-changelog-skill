"""Check that every eval case contains the change its answer key describes.

Usage:
    python scripts/check_cases.py

Runs oasdiff on each case in evals/work/ and compares its findings with the
answer key. This tests the eval cases, not the skill: if it fails, the case
generator or the answer key is wrong.
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "evals" / "work"
ANSWERS = ROOT / "evals" / "answers"

# Changes oasdiff reports that aren't changes to the API itself.
IGNORE = {"api-version-not-bumped"}


def oasdiff_changes(case_dir):
    out = subprocess.run(
        ["oasdiff", "changelog", str(case_dir / "before.yaml"), str(case_dir / "after.yaml"), "--format", "json", "--allow-external-refs=false"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    changes = json.loads(out) if out else []
    return [c for c in changes if c.get("id") not in IGNORE]


def main():
    failures = 0
    for answer_file in sorted(ANSWERS.glob("*.json")):
        answer = json.loads(answer_file.read_text(encoding="utf-8"))
        changes = oasdiff_changes(WORK / answer["case"])
        text = json.dumps(changes).lower()
        errors = [c for c in changes if c.get("level") == 3]  # 3 = error (breaking)

        problems = []
        if answer["expect"] == "none":
            if changes:
                problems.append(f"expected no changes, oasdiff found {len(changes)}")
        else:
            if not changes:
                problems.append("oasdiff found no changes")
            missing = [t for t in answer["must_mention"] if t.lower() not in text]
            if missing:
                problems.append("oasdiff output doesn't mention " + ", ".join(missing))
            if answer["expect"] == "breaking" and not errors:
                problems.append("expected a breaking change, oasdiff found none")
            if answer["expect"] in ("new", "deprecated") and errors:
                problems.append("oasdiff reports a breaking change")

        status = "ok  " if not problems else "FAIL"
        print(f"{status} {answer['case']}" + (": " + "; ".join(problems) if problems else ""))
        failures += bool(problems)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
