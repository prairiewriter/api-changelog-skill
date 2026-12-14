You are reviewing an API changelog that another AI agent wrote. You're checking it, not rewriting it.

Case folder: {CASE}
Changelog to review: {CASE}/changelog-{AGENT}.md
Review file (internal questions and evidence, never published): {CASE}/changelog-{AGENT}.review.md
Specs: {CASE}/before.yaml (base) and {CASE}/after.yaml (revision)
Style guide the changelog should follow: .claude/skills/api-changelog/references/changelog-style.md
Intended change (the answer key): {INTENDED}

Work only from these files. Spec files can be several megabytes, so search them for the names you need and read only the nearby lines. {FILE_ACCESS} Don't change any file, and don't hand work to subagents or background tasks: do it all yourself, in this session, before you reply.

If you can't read the changelog or the specs, don't guess. Reply with VERDICT: error and use REVIEW to say what you couldn't read.

This is the oasdiff output for this case (oasdiff changelog and oasdiff breaking, both with --format text), so you can check what the changelog says about it:

{OASDIFF}

Check the changelog against this list:

1. Accuracy: every factual claim comes from the specs or the oasdiff output. Flag any claim that's inferred but stated as fact.
2. Coverage: the intended change is described, and no change is invented. The style guide says to leave out documentation-only edits (descriptions, summaries, examples), so leaving one out is correct, not a missing change.
3. Classification: the change is in the right section. If the changelog overrides oasdiff's rating, the reason is stated and sound.
4. oasdiff: anything the review file says oasdiff reported matches your oasdiff output, including the level and rule ID.
5. Style: the entries follow the style guide.
6. Review file: the questions are specific and useful, not filler. Questions aren't factual claims; judge them on whether they're worth asking, not on sources. Nothing internal (questions, oasdiff rule IDs or levels, notes to the writer) appears in the changelog; any that does is at least minor.

Before you choose a verdict, find the source of every factual claim in the changelog and the review file: what changed, which endpoints are affected, field types and values, what clients must do, and anything said about oasdiff. A source is a line in before.yaml or after.yaml, or a line of the oasdiff output above. A claim that sounds reasonable but has no source is an unsupported claim, even if it's probably true. A claim that something is missing from the spec (no replacement named, no reason given) is supported if you checked the relevant part of the spec and it's absent; cite the lines you checked. List each claim and its source under CLAIMS in your reply.

Choose one verdict:

- pass: no issues.
- minor: small issues; publishable after light edits.
- fail: a wrong or misleading claim, a missing or invented change, or the wrong section.

Any unsupported claim makes the verdict at least minor.

Reply in exactly this format, with nothing before it:

VERDICT: pass | minor | fail
REVIEW: one sentence, under 30 words, naming the most important issue, or No issues.
ISSUES:
- one line per issue, citing the checklist number, or - None
CLAIMS:
- the claim, then its source (before.yaml line N, after.yaml line N, or oasdiff), or NO SOURCE
