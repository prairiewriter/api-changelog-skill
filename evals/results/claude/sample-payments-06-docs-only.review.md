Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

No open questions.

## Evidence

- oasdiff 1.35.0 `changelog`: "No changes to report, but the specs are different." 0 API changes (0 error, 0 warning, 0 info).
- oasdiff 1.35.0 `breaking`: "No breaking changes to report, but the specs are different."
- `oasdiff diff` shows one structural difference: `GET /payments` operation `description` changed from empty to " Updated wording for the eval." This is a documentation-only edit, so it is left out of the changelog per the style guide.
