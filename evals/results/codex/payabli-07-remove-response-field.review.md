Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /Bill/approval/{idBill}/{approved}`: The previous `responseData` field contained the bill identifier on success or the error reason on failure. Is there a replacement clients should use, or guidance for handling its removal?

## Evidence

- `GET /Bill/approval/{idBill}/{approved}`: `info [response-optional-property-removed]`
