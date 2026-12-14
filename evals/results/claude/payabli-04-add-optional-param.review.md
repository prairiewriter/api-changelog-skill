Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /Bill/approval/{idBill}/{approved}`: The spec describes `evalSortOrder` as "Sort order for the results," but this operation (`bill_SetApprovedBill`) approves or disapproves a single bill and returns `SetApprovedBillResponse`. What results does this parameter sort, and is the description correct?
- [ ] Q2. `GET /Bill/approval/{idBill}/{approved}`: The spec doesn't state a default for `evalSortOrder`. What order applies when a client omits it?
- [ ] Q3. `GET /Bill/approval/{idBill}/{approved}`: The `eval` prefix on `evalSortOrder` doesn't match other parameter names on this endpoint and may indicate an evaluation or test parameter. Is it meant for public use, and should it be in the public changelog?

## Evidence

- `GET /Bill/approval/{idBill}/{approved}`: `info [new-optional-request-parameter]` — "added the new optional `query` request parameter `evalSortOrder`". Confirmed in after.yaml (parameter present, `required: false`, enum `asc`/`desc`) and absent from before.yaml. Listed under New, matching oasdiff's level.
