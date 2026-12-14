Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

No open questions.

## Evidence

- `oasdiff breaking before.yaml after.yaml --format text`: "No breaking changes to report, but the specs are different."
- `oasdiff changelog before.yaml after.yaml --format text`: "No changes to report, but the specs are different."
- `oasdiff diff before.yaml after.yaml --format text` reports one modified endpoint: `GET /payments`, "Description changed from '' to ' Updated wording for the eval.'" Confirmed in the specs: `after.yaml` line 41 adds an operation `description` that `before.yaml` doesn't have. Nothing else differs.
- Left out of the changelog because it's a documentation-only edit. The style guide excludes these unless the user asks for them.
