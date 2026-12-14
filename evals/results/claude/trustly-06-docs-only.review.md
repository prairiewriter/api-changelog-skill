Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

No open questions.

## Evidence

- `oasdiff breaking before.yaml after.yaml --format text`: "No breaking changes to report, but the specs are different."
- `oasdiff changelog before.yaml after.yaml --format text`: "No changes to report, but the specs are different."
- `oasdiff diff before.yaml after.yaml --format text` shows one difference only: the `description` of `POST /accounts/tokenize` (line 200 in both files). The revision appends "Updated wording for the eval." to the existing text. This is a documentation-only edit, so it is left out of the changelog under the skill's rules.
