Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

No open questions.

## Evidence

- oasdiff 1.35.0 reported 0 API changes (0 error, 0 warning, 0 info). `oasdiff changelog`: "No changes to report, but the specs are different." `oasdiff breaking`: "No breaking changes to report, but the specs are different."
- `oasdiff diff` shows one structural difference: `POST /Bill/approval/{idBill}`: "Description changed from 'Send a bill to a user or list of users to approve.' to 'Send a bill to a user or list of users to approve. Updated wording for the eval.'" Confirmed in the specs at line 11485 of both files. This is a documentation-only edit, so it's left out of the changelog per the style guide.
