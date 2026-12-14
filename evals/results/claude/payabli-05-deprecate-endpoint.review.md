Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /Bill/approval/{idBill}`: The revision adds `deprecated: true` but names no replacement, and the description doesn't change. Which endpoint or workflow should clients use instead to send a bill for approval? (Other deprecated endpoints in this spec carry a `<Warning>` in the description that names a replacement; this one doesn't.)
- [ ] Q2. `POST /Bill/approval/{idBill}`: The spec gives no sunset date. Is there a date after which the endpoint will be removed or stop working, and should the changelog state it?
- [ ] Q3. `PUT /Bill/approval/{idBill}`: The sibling operation on the same path (Change bill approvers) is not deprecated. Is that intended, or should it be deprecated too?

## Evidence

- `POST /Bill/approval/{idBill}`: `info [endpoint-deprecated]`. Confirmed in the specs: the only text difference between before.yaml and after.yaml is `deprecated: true` added to the `post` operation (`operationId: bill_SendToApprovalBill`). oasdiff `breaking` reports no breaking changes.
