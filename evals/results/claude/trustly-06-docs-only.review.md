Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

No open questions.

## Evidence

- oasdiff 1.35.0 `changelog` and `breaking` report 0 API changes (0 error, 0 warning, 0 info): "No changes to report, but the specs are different."
- `oasdiff diff` shows one documentation-only difference: the description of `POST /accounts/tokenize` has the sentence "Updated wording for the eval." appended. Left out of the changelog because the style guide excludes documentation-only edits.
