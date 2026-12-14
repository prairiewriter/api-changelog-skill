Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /Bill/approval/{idBill}/{approved}`: The new `evalSortOrder` parameter is described as "Sort order for the results," but this operation (`bill_SetApprovedBill`) approves or disapproves a single bill and returns `SetApprovedBillResponse`, not a list. What does `evalSortOrder` sort, and what is the default order when it's omitted? The spec doesn't say.
- [ ] Q2. `GET /Bill/approval/{idBill}/{approved}`: The `eval` prefix in `evalSortOrder` is unlike the endpoint's other parameter names, which could mean it's for internal evaluation or testing. Is it meant for public use, and should it be in the public changelog?

## Evidence

- `GET /Bill/approval/{idBill}/{approved}`: `info [new-optional-request-parameter]`: "added the new optional `query` request parameter `evalSortOrder`". Checked in the spec: `after.yaml` lines 11627–11635 define `evalSortOrder` (`in: query`, `required: false`, `type: string`, `enum: [asc, desc]`). It isn't in `before.yaml`. Listed under New, as oasdiff classifies it.
- `oasdiff breaking`: "No breaking changes to report, but the specs are different."
