---
name: api-changelog
description: Drafts API changelog entries from two versions of an OpenAPI spec. Use when asked to write release notes or a changelog for API changes, compare two OpenAPI files, or find breaking changes between spec versions. Runs oasdiff for the facts, then writes the entries in plain language and lists anything it couldn't verify.
license: MIT
compatibility: Requires the oasdiff CLI (v1.15.0 or later for OpenAPI 3.1) and read access to both spec files.
---

# API changelog

Write changelog entries for the differences between a base OpenAPI spec and a revised one. The goal is an entry a developer can act on, and nothing the specs don't support.

## Rules

- **oasdiff is the source of truth for what changed.** Never add a change that isn't in its output. Never drop a change that is, unless it's documentation-only (see step 4).
- **Don't guess.** If you can't tell why something changed, what replaces it, or when it takes effect, say so in "Needs review." Don't invent version numbers, dates, or migration steps.
- **Quote oasdiff, don't paraphrase it.** When you mention what oasdiff reported, give the rule ID and level exactly as they appear in its output, for example `error [request-parameter-became-required]`. Don't describe its findings from memory.
- **Breaking changes come first,** every time.

## Steps

1. **Find the two specs.** You need a base (old) file and a revision (new) file. For a multi-file spec, use each version's root file; oasdiff follows `$ref`s. If either file is missing, stop and ask.

2. **Run oasdiff.** Run both commands and keep the output:

   ```
   oasdiff breaking <base> <revision> --format text
   oasdiff changelog <base> <revision> --format text
   ```

   Use `--format text`. It shows each change's level (`error`, `warning`, or `info`) and rule ID. The markdown format marks every breaking change with a `:warning:` icon and leaves out the level, so don't use it to judge severity.

   If `oasdiff` isn't found, stop and tell the user to install it (see `scripts/setup` in the repo). Don't try to diff the files by reading them.

3. **Check each change against the specs.** For every item in the changelog output, find the operation or schema in both files and confirm the change is real. Spec files can be several megabytes, so search for the path, parameter, or schema name and read only the surrounding lines. Don't load a whole spec file. Note which endpoints a shared schema change affects. If oasdiff and the files disagree, list it under "Needs review."

4. **Sort the changes** into the sections in [the style guide](references/changelog-style.md): Breaking changes, New, Changed, Deprecated. Leave out documentation-only edits (descriptions, summaries, examples) unless the user asks for them.

5. **Write the entries** following [the style guide](references/changelog-style.md). Each entry names the endpoint or schema, says what changed, and, for breaking changes, says what a client must do, if the specs make that clear.

6. **If nothing changed,** say: "No API changes found between these versions." Don't pad the changelog.

7. **End with "Needs review"** listing anything you couldn't confirm. If there's nothing, write "Nothing to review."

## Output

Return Markdown in this order. Omit empty sections, except "Needs review."

```markdown
## Breaking changes
## New
## Changed
## Deprecated
## Needs review
```
