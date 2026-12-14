Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /Bill/approval/{idBill}/{approved}`: What results does `evalSortOrder` sort, and which field or ordering does it control? The spec says only “Sort order for the results.”

## Evidence

- `GET /Bill/approval/{idBill}/{approved}`: `info [new-optional-request-parameter]`