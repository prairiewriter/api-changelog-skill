Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

No open questions.

## Evidence

- `oasdiff breaking before.yaml after.yaml --format text`: "No breaking changes to report, but the specs are different."
- `oasdiff changelog before.yaml after.yaml --format text`: "No changes to report, but the specs are different."
- `oasdiff diff` shows one difference, and it's documentation-only. It's left out of the changelog under the style guide's rule against documentation-only edits:
  - `POST /Bill/approval/{idBill}`: The operation `description` changes from "Send a bill to a user or list of users to approve." to "Send a bill to a user or list of users to approve. Updated wording for the eval." Checked in both files at line 11485.
