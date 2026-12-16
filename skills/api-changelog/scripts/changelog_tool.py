"""Deterministic helpers for the api-changelog skill.

    python changelog_tool.py doctor
    python changelog_tool.py prepare BASE REVISION --changelog OUT.md
    python changelog_tool.py prepare --base-ref TAG REVISION --changelog OUT.md
    python changelog_tool.py prepare BASE REVISION --allow-external-refs
    python changelog_tool.py check OUT.md
    python changelog_tool.py claims OUT.md

doctor   Checks the setup: Python, oasdiff and its version, git, and where the
         skill is installed. Says what to fix.
prepare  Runs oasdiff on the two specs, stops on any error, and saves the
         facts next to the changelog, in OUT.facts.json. With --base-ref, it
         gets the base spec from git, for example from the last release tag.
         It doesn't follow a $ref to another file or a URL unless you add
         --allow-external-refs, which you should do only if you trust both
         specs. It requires oasdiff 1.35.0 or later, for security fixes.
check    Checks the changelog and its review file against the facts: both
         files exist and are UTF-8, the review file has the right format,
         nothing internal is in the changelog, every change oasdiff found is
         in the changelog or the review file, and every name in code format
         exists in the specs. Exits with status 1 if anything fails.
claims   Lists the changelog's sentences that make a claim a spec rarely
         supports: how the server behaves, what a response contains, a
         reason, a migration step, a date, or a version. It's a reading
         list for the reviewers, not a check: it never fails. Each listed
         sentence stays only if the spec states it or Engineering confirms it.

The facts file and the review file are internal. Don't publish them.
Only the Python standard library is used.
"""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_changelog as render  # noqa: E402

# 1.35.0 is the tested version, and it includes the fixes for CVE-2026-53508
# and CVE-2026-134818 (external $ref policy bypasses). Older versions can
# follow external references even when told not to.
MIN_OASDIFF = (1, 35, 0)
MIN_OASDIFF_TEXT = "1.35.0"
TESTED_OASDIFF = "1.35.0"

# By default, oasdiff follows a $ref to another file or a URL. A spec could
# use that to read local files or reach internal addresses, so prepare turns
# it off unless the person running it says they trust both specs.
NO_EXTERNAL_REFS = "--allow-external-refs=false"
EXTERNAL_REF_ERROR = "disallowed external reference"

CHANGE = re.compile(r"^(error|warning|info)\s+\[([a-z0-9-]+)\]")
IN_API = re.compile(r"^\s+in API\s+([A-Z]+)\s+(\S+)")
CODE_SPAN = re.compile(r"`([^`\n]+)`")
OPERATION = re.compile(r"^(GET|POST|PUT|PATCH|DELETE|HEAD|OPTIONS|TRACE)\s+(\S+)$")
RULE = re.compile(r"^(error|warning|info) \[[a-z0-9-]+\]$")
NO_CHANGES = "no api changes found"
ENTRY_SECTIONS = ("breaking", "new", "added", "changed", "deprecat", "fixed")
HEADING = re.compile(r"^#{1,6}\s+(.*)")
ITEM = re.compile(r"^(\s*)(?:[-*+]|\d+[.)])\s+(.*)")


# --- helpers ----------------------------------------------------------------

def read(path):
    """Return (text, is_utf8). Falls back to Windows-1252 so a bad file is reported, not fatal."""
    data = Path(path).read_bytes()
    try:
        return data.decode("utf-8-sig"), True
    except UnicodeDecodeError:
        return data.decode("cp1252", errors="replace"), False


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, r.stdout, r.stderr


def find_oasdiff():
    return shutil.which("oasdiff")


def oasdiff_version(exe):
    code, out, err = run([exe, "--version"])
    m = re.search(r"(\d+)\.(\d+)\.(\d+)", out + err)
    return tuple(int(x) for x in m.groups()) if m else None


def is_swagger2(path):
    head = read(path)[0][:4000]
    return bool(re.search(r"""^\s*["']?swagger["']?\s*:\s*["']?2""", head, re.M))


def facts_path(changelog):
    return Path(changelog).with_name(Path(changelog).stem + ".facts.json")


def review_path(changelog):
    return render.review_path(Path(changelog))


def parse_changes(text):
    """Parse `oasdiff changelog --format text` into a list of changes.

    Each change starts with a line such as
        error   [request-parameter-became-required] at after.yaml
    followed by its location, such as
                in API POST /accounts/tokenize
    """
    changes, current = [], None
    for line in text.splitlines():
        m = CHANGE.match(line)
        if m:
            current = {"level": m.group(1), "id": m.group(2), "method": None, "path": None, "detail": ""}
            changes.append(current)
            continue
        if current is None:
            continue
        api = IN_API.match(line)
        if api and current["path"] is None:
            current["method"], current["path"] = api.group(1), api.group(2)
        elif line.strip() and not line.strip().startswith("in "):
            current["detail"] = (current["detail"] + " " + line.strip()).strip()
    return changes


def names(text):
    """Names in code format, without oasdiff rule IDs. `GET /x` becomes /x."""
    found = []
    for span in CODE_SPAN.findall(text):
        span = span.strip()
        if not span or RULE.match(span):
            continue
        op = OPERATION.match(span)
        found.append(op.group(2) if op else span)
    return list(dict.fromkeys(found))


def unknown_names(text, specs):
    return [n for n in names(text) if not any(n in s for s in specs)]


def path_pattern(path):
    """Match a path as a whole, so /refunds doesn't match /payments/{id}/refunds."""
    return re.compile(r"(?<![\w/{}.-])" + re.escape(path) + r"(?![\w/{}.-])")


def section_items(text, keep):
    """Top-level list items, with their nested lines, under headings for which keep(title) is true."""
    items, current, in_section = [], None, False
    for line in text.splitlines():
        h = HEADING.match(line)
        if h:
            in_section = keep(h.group(1).lower())
            current = None
            continue
        if not in_section:
            continue
        m = ITEM.match(line)
        if m and not m.group(1):
            current = [m.group(2)]
            items.append(current)
        elif current is not None and line.strip():
            current.append(line.strip())
    return [" ".join(i) for i in items]


def entries(changelog_text):
    return section_items(changelog_text, lambda title: any(k in title for k in ENTRY_SECTIONS))


def questions(review_text):
    return section_items(review_text, lambda title: "question" in title)


def review_format_problems(text):
    problems = []
    lines = text.lstrip().splitlines()
    if not lines or not lines[0].startswith("Internal"):
        problems.append("The review file must start with the line \"Internal: don't publish. ...\".")
    headings = [l.lower() for l in lines if re.match(r"^#{1,6}\s", l)]
    if not any("question" in h for h in headings):
        problems.append("The review file has no \"Questions for Engineering\" heading.")
    if not any("evidence" in h for h in headings):
        problems.append("The review file has no \"Evidence\" heading.")
    return problems


# --- claims for a person to confirm ----------------------------------------
# The style guide asks for what the spec says, not what the server will do.
# These patterns find sentences that may go further. They're deliberately
# broad: a false positive costs a reviewer a few seconds; a miss can publish
# an invented claim.

MONTHS = r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
CLAIM_KINDS = [
    ("behavior", re.compile(r"\b(will|may(?!\s+\d)|might|could|would|reject(?:s|ed)?|fail(?:s|ed|ure)?|errors?|break(?:s)?|broken"
                            r"|stop(?:s|ped)? working|still work(?:s)?|continue(?:s)? to|no longer (?:work|accept|return|serve)\w*"
                            r"|silently|ignored?)\b", re.I)),
    ("response content", re.compile(r"\breturn(?:s|ed)?\b", re.I)),
    ("reason", re.compile(r"\b(because|due to|in order to|so that|to improve|for security)\b", re.I)),
    ("migration", re.compile(r"\b(instead|replaced by|replacement|migrate|migration|switch to|upgrade)\b", re.I)),
    ("date", re.compile(r"\b(?:" + MONTHS + r"\s+\d{1,2}(?:,\s*\d{4})?|\d{1,2}\s+" + MONTHS + r"|" + MONTHS + r"\s+\d{4}"
                        r"|\d{4}-\d{2}-\d{2}|Q[1-4]\s*\d{4}|sunset|end[- ]of[- ]life)\b", re.I)),
    ("version", re.compile(r"\b(?:v\d+(?:\.\d+)*|\d+\.\d+\.\d+)\b")),
]


def claims(changelog_text):
    """Return [(line_number, kinds, text)] for lines whose prose makes a claim
    a spec rarely states. Text in code format is ignored, so a field named
    `error` or a path with a version isn't flagged. Headings are skipped."""
    found = []
    for n, line in enumerate(changelog_text.splitlines(), 1):
        if not line.strip() or HEADING.match(line):
            continue
        prose = CODE_SPAN.sub(" ", line)
        kinds = [kind for kind, pattern in CLAIM_KINDS if pattern.search(prose)]
        # "may" is also a month: it's a date only when a number follows it.
        if "date" in kinds and not dict(CLAIM_KINDS)["date"].search(re.sub(r"\bmay\b(?!\s+\d)", " ", prose, flags=re.I)):
            kinds.remove("date")
        if kinds:
            found.append((n, kinds, line.strip()))
    return found


# --- verification, shared with the eval scoring ----------------------------

def verify(changelog, review, base, revision, changes):
    """Return (failures, warnings) for a changelog and its review file."""
    failures, warnings = [], []
    changelog, review = Path(changelog), Path(review)

    if not changelog.is_file():
        return [f"No changelog at {changelog}. Save it at exactly that path."], warnings
    text, ok = read(changelog)
    if not ok:
        failures.append(f"{changelog.name} isn't UTF-8. Save it as UTF-8.")
    if not review.is_file():
        failures.append(f"No review file at {review}. Always write one, even with no questions.")
        rtext = ""
    else:
        rtext, rok = read(review)
        if not rok:
            failures.append(f"{review.name} isn't UTF-8. Save it as UTF-8.")
        failures += review_format_problems(rtext)

    leaks = [p for p in render.problems(text, None)]
    failures += [p.replace("Move tool output to the review file.", "Move it to the review file.") for p in leaks]

    api_changes = [c for c in changes if c["path"]]
    if not api_changes:
        if NO_CHANGES not in text.lower():
            failures.append('oasdiff found no API changes, so the changelog must say "No API changes found between these versions."')
    changelog_entries, review_questions = entries(text), questions(rtext)
    for c in api_changes:
        label = f"{c['method']} {c['path']}"
        pattern = path_pattern(c["path"])
        if any(pattern.search(e) for e in changelog_entries):
            continue
        if any(pattern.search(q) for q in review_questions):
            warnings.append(f"{label} ({c['id']}) is only a question in the review file, not a changelog entry. Add the entry once Engineering answers.")
        else:
            failures.append(f"oasdiff reported {c['level']} [{c['id']}] on {label}, but no changelog entry and no review question names {c['path']}.")

    specs = [read(p)[0] for p in (base, revision) if p and Path(p).is_file()]
    if specs:
        for n in unknown_names(text, specs):
            warnings.append(f"`{n}` is in the changelog but in neither spec. Check that it isn't invented.")
    return failures, warnings


# --- commands ---------------------------------------------------------------

def cmd_doctor(_args):
    ok = True
    print(f"Python {sys.version.split()[0]}: OK" if sys.version_info >= (3, 8) else "Python 3.8 or later is required.")
    ok &= sys.version_info >= (3, 8)
    exe = find_oasdiff()
    if not exe:
        print("oasdiff: NOT FOUND. Install it: https://github.com/oasdiff/oasdiff#installation, then open a new terminal.")
        ok = False
    else:
        v = oasdiff_version(exe)
        if v is None:
            print(f"oasdiff at {exe}: couldn't read its version. Run `oasdiff --version`. "
                  f"Version {MIN_OASDIFF_TEXT} or later is required.")
            ok = False
        elif v < MIN_OASDIFF:
            print(f"oasdiff {'.'.join(map(str, v))}: too old. Version {MIN_OASDIFF_TEXT} or later is required, "
                  "for security fixes; upgrade it.")
            ok = False
        else:
            print(f"oasdiff {'.'.join(map(str, v))}: OK (tested with {TESTED_OASDIFF})")
    print("git: OK" if shutil.which("git") else "git: not found. Only needed for --base-ref.")
    skill = Path(__file__).resolve().parent.parent
    print(f"Skill folder: {skill}")
    if skill.parent.name == "skills" and skill.parent.parent.name in (".claude", ".agents"):
        agent = "Claude Code" if skill.parent.parent.name == ".claude" else "Codex CLI"
        print(f"Installed for {agent} in {skill.parent.parent.parent}")
    else:
        print("Not in a .claude/skills or .agents/skills folder. Copy the skill there so your agent finds it.")
    print("Ready." if ok else "Fix the items above, then run doctor again.")
    return 0 if ok else 1


def cmd_prepare(args):
    changelog = Path(args.changelog)
    revision = Path(args.revision)
    exe = find_oasdiff()
    if not exe:
        print(f"oasdiff isn't installed or isn't on the PATH. Install oasdiff {MIN_OASDIFF_TEXT} or later: "
              "https://github.com/oasdiff/oasdiff#installation", file=sys.stderr)
        return 2
    v = oasdiff_version(exe)
    if v is None:
        print(f"Couldn't read the version of oasdiff at {exe}. Install oasdiff {MIN_OASDIFF_TEXT} or later.", file=sys.stderr)
        return 2
    if v < MIN_OASDIFF:
        print(f"oasdiff {'.'.join(map(str, v))} is too old. Install {MIN_OASDIFF_TEXT} or later, which has security fixes.",
              file=sys.stderr)
        return 2

    if args.base_ref:
        if args.base:
            print("Give either BASE or --base-ref, not both.", file=sys.stderr)
            return 2
        if not revision.is_file():
            print(f"Spec not found: {revision}", file=sys.stderr)
            return 2
        code, top, err = run(["git", "-C", str(revision.resolve().parent), "rev-parse", "--show-toplevel"])
        if code != 0:
            print(f"{revision} isn't in a git repository, so --base-ref can't be used. Give the base spec file instead.", file=sys.stderr)
            return 2
        top = Path(top.strip())
        try:
            spec_in_git = revision.resolve().relative_to(top.resolve()).as_posix()
        except ValueError:
            print(f"{revision} isn't inside the repository at {top}.", file=sys.stderr)
            return 2
        code, out, err = run(["git", "-C", str(top), "show", f"{args.base_ref}:{spec_in_git}"])
        if code != 0:
            print(f"git couldn't get {spec_in_git} at {args.base_ref}: {err.strip()}", file=sys.stderr)
            return 2
        base = changelog.with_name(changelog.stem + ".base.yaml")
        base.parent.mkdir(parents=True, exist_ok=True)
        base.write_text(out, encoding="utf-8")
    else:
        if not args.base:
            print("Give the base spec, or --base-ref with a git tag or commit.", file=sys.stderr)
            return 2
        base = Path(args.base)

    for p in (base, revision):
        if not p.is_file():
            print(f"Spec not found: {p}", file=sys.stderr)
            return 2
        if is_swagger2(p):
            print(f"{p} is a Swagger 2.0 spec. oasdiff reads OpenAPI 3.0 and 3.1 only. Convert it first.", file=sys.stderr)
            return 2

    refs = [] if args.allow_external_refs else [NO_EXTERNAL_REFS]
    for command in ("changelog", "breaking"):
        code, out, err = run([exe, command, str(base), str(revision), "--format", "text", *refs])
        if code != 0:
            detail = err.strip() or out.strip()
            if EXTERNAL_REF_ERROR in detail:
                print("A spec refers to another file or a URL with $ref, and prepare doesn't follow those unless you "
                      "say you trust both specs. If you do, run prepare again with --allow-external-refs. "
                      f"Don't write a changelog from a failed run.\n{detail}", file=sys.stderr)
            else:
                print(f"oasdiff failed. Don't write a changelog from a failed run.\n{detail}", file=sys.stderr)
            return 2
        if command == "changelog":
            changelog_out = out
        else:
            breaking_out = out

    changes = parse_changes(changelog_out)
    facts = {
        "note": "Internal. Written by changelog_tool.py prepare. Don't publish.",
        "oasdiff_version": ".".join(map(str, v)),
        "external_refs_allowed": bool(args.allow_external_refs),
        "base": str(base.resolve()),
        "revision": str(revision.resolve()),
        "base_sha256": sha256(base),
        "revision_sha256": sha256(revision),
        "changelog": str(changelog.resolve()),
        "changes": changes,
        "oasdiff_changelog": changelog_out,
        "oasdiff_breaking": breaking_out,
    }
    fp = facts_path(changelog)
    fp.parent.mkdir(parents=True, exist_ok=True)
    fp.write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8")

    api = [c for c in changes if c["path"]]
    print(f"oasdiff {facts['oasdiff_version'] or '(version unknown)'}: {len(api)} API changes "
          f"({sum(c['level'] == 'error' for c in api)} error, {sum(c['level'] == 'warning' for c in api)} warning, "
          f"{sum(c['level'] == 'info' for c in api)} info).")
    print(f"Write the changelog to: {changelog.resolve()}")
    print(f"Write the review file to: {review_path(changelog).resolve()}")
    # Repeat the script path exactly as it was typed, so the command still
    # matches a permission rule written for that path.
    print(f"Then run: python {sys.argv[0].replace(chr(92), '/')} check {changelog.as_posix()}\n")
    print("oasdiff changelog:\n" + changelog_out.strip())
    print("\noasdiff breaking:\n" + (breaking_out.strip() or "(none)"))
    return 0


def cmd_check(args):
    changelog = Path(args.changelog)
    fp = facts_path(changelog)
    if not fp.is_file():
        print(f"No facts file at {fp}. Run prepare first, with --changelog {changelog.as_posix()}.", file=sys.stderr)
        return 2
    facts = json.loads(fp.read_text(encoding="utf-8"))
    for key in ("base", "revision"):
        p = Path(facts[key])
        if not p.is_file() or sha256(p) != facts[f"{key}_sha256"]:
            print(f"The {key} spec changed or moved since prepare ran ({p}). Run prepare again.", file=sys.stderr)
            return 2
    failures, warnings = verify(changelog, review_path(changelog), facts["base"], facts["revision"], facts["changes"])
    for w in warnings:
        print("WARNING: " + w)
    for f in failures:
        print("FAIL: " + f)
    if failures:
        print(f"\n{len(failures)} problems. Fix them, then run check again.")
        return 1
    rtext = read(review_path(changelog))[0]
    open_q = len(render.open_questions(rtext))
    print(f"PASS: {changelog} and its review file are complete and well-formed. "
          f"{open_q} open questions for Engineering. Warnings: {len(warnings)}.")
    return 0


def cmd_claims(args):
    changelog = Path(args.changelog)
    if not changelog.is_file():
        print(f"No changelog at {changelog}.", file=sys.stderr)
        return 2
    found = claims(read(changelog)[0])
    if not found:
        print(f"No sentences in {changelog} make a claim about behavior, response content, reasons, migration, dates, or versions.")
        return 0
    print(f"{len(found)} lines in {changelog} make a claim that a spec rarely states. "
          "Keep each only if the spec states it or Engineering confirms it:\n")
    for n, kinds, text in found:
        print(f"  Line {n} ({', '.join(kinds)}): {text}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Deterministic helpers for the api-changelog skill.")
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor", help="check the setup")
    p = sub.add_parser("prepare", help="run oasdiff and save the facts")
    p.add_argument("base", nargs="?", help="the spec from the last release")
    p.add_argument("revision", help="the spec for this release")
    p.add_argument("--base-ref", help="get the base spec from git at this tag or commit, at the revision's path")
    p.add_argument("--changelog", default="changelog-draft.md", help="where the changelog will be saved")
    p.add_argument("--allow-external-refs", action="store_true",
                   help="follow $refs to other files or URLs; use only when you trust both specs")
    c = sub.add_parser("check", help="check the changelog and review file")
    c.add_argument("changelog")
    k = sub.add_parser("claims", help="list sentences for the reviewers to confirm")
    k.add_argument("changelog")
    args = ap.parse_args(argv)
    return {"doctor": cmd_doctor, "prepare": cmd_prepare, "check": cmd_check, "claims": cmd_claims}[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
