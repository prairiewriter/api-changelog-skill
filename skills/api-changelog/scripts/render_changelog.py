"""Render a reviewed changelog as a styled HTML page.

Usage:
    python render_changelog.py CHANGELOG.md [-o OUT.html] [--css FILE] [--title TITLE] [--draft]

The skill writes two files: the changelog (CHANGELOG.md) and a review file
next to it (CHANGELOG.review.md) with the questions for Engineering. The
review file is internal and is never rendered.

Before it renders, the script checks that nothing internal can be published:

- The review file exists, next to the changelog, and has a questions
  heading. Without it, the script can't tell whether the questions were
  answered, so it doesn't render.
- Every question in the review file is answered: under any heading that
  mentions questions, each list item must start with a checked box, "[x]".
  An item with an empty box, or with no box at all, counts as open.
- The changelog has no "Needs review" or "Questions" heading.
- The changelog doesn't mention oasdiff or quote an oasdiff rule, such as
  "error [request-parameter-became-required]". Those belong in the review file.

If a check fails, the script writes nothing and exits with status 1. To
preview a changelog that's still in review, use --draft. A draft page has a
banner that says it isn't for publication.

The page embeds the stylesheet, so it's a single file. By default the
stylesheet is assets/changelog.css in the skill folder. Edit that file, or
pass --css, to apply your own branding.

Only the Python standard library is used.
"""

import argparse
import html
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CSS = SKILL_DIR / "assets" / "changelog.css"

# Section heading keywords -> CSS class. The first match wins.
SECTION_KINDS = [
    ("breaking", "breaking"),
    ("deprecat", "deprecated"),
    ("new", "new"),
    ("added", "new"),
    ("changed", "changed"),
    ("fixed", "changed"),
]

INTERNAL_HEADING = re.compile(r"^#{1,6}\s+.*\b(needs review|questions?|internal)\b", re.I | re.M)
MENTIONS_OASDIFF = re.compile(r"\boasdiff\b|\b(error|warning|info) \[[a-z0-9-]+\]", re.I)
ANY_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(.*)$")
CHECKED = re.compile(r"^\[[xX]\]\s*")


def read_text(path):
    """Read UTF-8. Fall back to Windows-1252, which some agents write on
    Windows, and say so, so a curly quote doesn't stop the render."""
    data = path.read_bytes()
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        print(f"Note: {path} isn't UTF-8. Read it as Windows-1252. Save it as UTF-8 before you publish.", file=sys.stderr)
        return data.decode("cp1252", errors="replace")


def review_path(changelog):
    """changelog-draft.md -> changelog-draft.review.md"""
    return changelog.with_name(changelog.stem + ".review.md")


def open_questions(review_text):
    """Top-level list items under a 'questions' heading that aren't checked."""
    found, in_questions = [], False
    for line in review_text.splitlines():
        h = re.match(r"^#{1,6}\s+(.*)", line)
        if h:
            in_questions = "question" in h.group(1).lower()
            continue
        if not in_questions or (line[:1] in (" ", "\t")):
            continue  # nested lines are part of the question above
        m = ANY_ITEM.match(line)
        if m and not CHECKED.match(m.group(1)):
            found.append(re.sub(r"^\[ \]\s*", "", m.group(1)).strip())
    return found


QUESTIONS_HEADING = re.compile(r"^#{1,6}\s+.*question", re.I | re.M)


def problems(changelog_text, review_text):
    """Return the reasons the changelog can't be published yet.

    review_text is None when only the changelog is checked; main() reports
    a missing review file itself."""
    found = []
    if review_text is not None:
        if not QUESTIONS_HEADING.search(review_text):
            found.append("The review file has no questions heading, so open questions can't be checked.")
        for q in open_questions(review_text):
            found.append("Open question in the review file: " + q[:120])
    for m in INTERNAL_HEADING.finditer(changelog_text):
        found.append("Internal section in the changelog: " + m.group(0).strip())
    for n, line in enumerate(changelog_text.splitlines(), 1):
        if MENTIONS_OASDIFF.search(line):
            found.append(f"Line {n} mentions oasdiff. Move tool output to the review file.")
    return found


# --- Markdown subset -------------------------------------------------------
# Headings, paragraphs, nested bullet or numbered lists, inline code, bold,
# italics with underscores, and links. That's all a changelog needs.

CODE_SPAN = re.compile(r"`([^`]+)`")
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
BOLD = re.compile(r"\*\*(.+?)\*\*")
ITALIC = re.compile(r"(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])")
LIST_ITEM = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")


def safe_url(url):
    if re.match(r"^(https?://|mailto:|#|/|\./|\.\./|[\w\-./]+$)", url) and not url.lower().startswith("javascript:"):
        return url
    return "#"


def inline(text):
    """Convert inline Markdown to HTML. Code spans are protected first."""
    codes = []

    def keep(m):
        codes.append("<code>" + html.escape(m.group(1)) + "</code>")
        return f"\x00{len(codes) - 1}\x00"

    text = CODE_SPAN.sub(keep, text)
    text = html.escape(text, quote=False)
    text = LINK.sub(lambda m: f'<a href="{html.escape(safe_url(m.group(2)))}">{m.group(1)}</a>', text)
    text = BOLD.sub(r"<strong>\1</strong>", text)
    text = ITALIC.sub(r"<em>\1</em>", text)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], text)


def entry(text):
    """Mark the target of an entry, the code span before the first colon."""
    m = re.match(r"^(`[^`]+`(?:\s+\w+)?):\s+(.*)$", text)
    if m:
        return f'<span class="cl-target">{inline(m.group(1))}:</span> {inline(m.group(2))}'
    return inline(text)


def section_kind(title):
    low = title.lower()
    return next((kind for key, kind in SECTION_KINDS if key in low), "other")


def slug(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") or "section"


def render_body(markdown):
    """Return (title, body_html)."""
    out, title = [], None
    stack = []  # open lists: (indent, tag)
    para = []
    in_section = False
    item_open = False

    def close_para():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    def close_lists(to_indent=-1):
        nonlocal item_open
        while stack and stack[-1][0] > to_indent:
            out.append("</li>")
            out.append(f"</{stack.pop()[1]}>")
        item_open = bool(stack)

    for raw in markdown.splitlines():
        line = raw.rstrip()
        if not line.strip():
            close_para()
            continue

        h = HEADING.match(line)
        if h:
            close_para()
            close_lists()
            level, text = len(h.group(1)), h.group(2)
            if level == 1 and title is None:
                title = text
                continue
            if level <= 2:
                if in_section:
                    out.append("</section>")
                out.append(f'<section class="cl-section cl-{section_kind(text)}" id="{slug(text)}">')
                out.append(f"<h2>{inline(text)}</h2>")
                in_section = True
            else:
                out.append(f"<h{level}>{inline(text)}</h{level}>")
            continue

        li = LIST_ITEM.match(line)
        if li:
            close_para()
            indent = len(li.group(1).replace("\t", "    "))
            tag = "ol" if li.group(2)[0].isdigit() else "ul"
            if stack and indent > stack[-1][0]:
                out.append(f'<{tag} class="cl-list">')
                stack.append((indent, tag))
            else:
                while stack and indent < stack[-1][0]:
                    out.append("</li>")
                    out.append(f"</{stack.pop()[1]}>")
                if stack:
                    out.append("</li>")
                else:
                    out.append(f'<{tag} class="cl-list">')
                    stack.append((indent, tag))
            out.append("<li>" + entry(li.group(3)))
            item_open = True
            continue

        if item_open and raw[:1] in (" ", "\t"):
            # A continuation line or paragraph inside a list item.
            out.append('<p class="cl-more">' + inline(line.strip()) + "</p>")
            continue

        close_lists()
        para.append(line.strip())

    close_para()
    close_lists()
    if in_section:
        out.append("</section>")
    return title, "\n".join(out)


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
{css}
</style>
</head>
<body>
<main class="changelog{draft_class}">
{banner}<header class="cl-header">
<p class="cl-eyebrow">API changelog</p>
<h1>{title}</h1>
</header>
{body}
</main>
</body>
</html>
"""


def render(markdown, css, title=None, draft_notes=None):
    found_title, body = render_body(markdown)
    page_title = html.escape(title or found_title or "API changelog")
    banner = ""
    if draft_notes is not None:
        items = "".join(f"<li>{html.escape(n)}</li>" for n in draft_notes)
        detail = f"<ul>{items}</ul>" if items else ""
        banner = f'<div class="cl-draft-banner" role="note"><strong>Draft: not for publication.</strong>{detail}</div>\n'
    return PAGE.format(
        title=page_title,
        css=css,
        draft_class=" is-draft" if draft_notes is not None else "",
        banner=banner,
        body=body,
    )


def main(argv=None):
    ap = argparse.ArgumentParser(description="Render a reviewed changelog as a styled HTML page.")
    ap.add_argument("changelog", type=Path)
    ap.add_argument("-o", "--output", type=Path, help="default: the changelog's name with .html")
    ap.add_argument("--css", type=Path, default=DEFAULT_CSS, help="stylesheet to embed")
    ap.add_argument("--title", help="page title; default: the changelog's first # heading")
    ap.add_argument("--draft", action="store_true", help="render even with open questions, with a draft banner")
    args = ap.parse_args(argv)

    if not args.changelog.is_file():
        print(f"Changelog not found: {args.changelog}", file=sys.stderr)
        return 2
    if not args.css.is_file():
        print(f"Stylesheet not found: {args.css}", file=sys.stderr)
        return 2

    text = read_text(args.changelog)
    rpath = review_path(args.changelog)
    review = read_text(rpath) if rpath.is_file() else None

    found = problems(text, review)
    if review is None:
        found.insert(0, f"No review file at {rpath}. The skill writes it next to the changelog; "
                        "without it, open questions can't be checked.")
    if found and not args.draft:
        print("Not rendered. Fix these first, or use --draft to preview:", file=sys.stderr)
        for p in found:
            print("  - " + p, file=sys.stderr)
        return 1

    out = args.output or args.changelog.with_suffix(".html")
    page = render(text, args.css.read_text(encoding="utf-8"), args.title, found if args.draft else None)
    out.write_text(page, encoding="utf-8")
    print(f"Wrote {out}" + (" (draft)" if args.draft else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
