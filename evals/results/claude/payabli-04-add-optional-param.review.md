Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /Bill/approval/{idBill}/{approved}`: This operation (`bill_SetApprovedBill`) approves or disapproves a single bill, and its 200 response is `SetApprovedBillResponse`. The new `evalSortOrder` parameter is described only as "Sort order for the results." What results does it sort, and by which field? The changelog entry repeats the spec's wording; please confirm or supply a clearer description.
- [ ] Q2. `GET /Bill/approval/{idBill}/{approved}`: The spec gives no default for `evalSortOrder`. What order applies when it's omitted? Add it to the changelog entry if it should be documented.
- [ ] Q3. `GET /Bill/approval/{idBill}/{approved}`: The "eval" prefix and the mismatch with this endpoint's purpose suggest the parameter may be internal or experimental. Should it be in the public changelog?

## Evidence

- `GET /Bill/approval/{idBill}/{approved}`: `info [new-optional-request-parameter]` ("added the new optional `query` request parameter `evalSortOrder`"). Confirmed in after.yaml (query, `required: false`, string enum `asc`/`desc`); not present in before.yaml. oasdiff breaking reported no breaking changes.
