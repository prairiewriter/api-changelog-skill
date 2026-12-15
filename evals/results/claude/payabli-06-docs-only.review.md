Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

No open questions.

## Evidence

- oasdiff 1.35.0 `changelog`: "No changes to report, but the specs are different." 0 API changes (0 error, 0 warning, 0 info).
- oasdiff 1.35.0 `breaking`: "No breaking changes to report, but the specs are different."
- `oasdiff diff` shows one documentation-only difference, left out of the changelog per the style guide:
  - `POST /Bill/approval/{idBill}`: Description changed from 'Send a bill to a user or list of users to approve.' to 'Send a bill to a user or list of users to approve. Updated wording for the eval.'
