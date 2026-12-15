Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /Bill/approval/{idBill}/{approved}`: What results does `evalSortOrder` sort, and when should clients use it? The description says “Sort order for the results,” but the operation approves or disapproves a bill.

## Evidence

- `GET /Bill/approval/{idBill}/{approved}`: `info [new-optional-request-parameter]`
