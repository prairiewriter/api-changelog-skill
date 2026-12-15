Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /Bill/approval/{idBill}`: The spec marks this endpoint `deprecated: true` but names no replacement, and its description wasn't updated with a deprecation notice (unlike the other deprecated endpoints in this spec, which carry a `<Warning>` block pointing to a replacement). What should clients use instead to send a bill for approval?
- [ ] Q2. `POST /Bill/approval/{idBill}`: The spec gives no sunset date. Is there a date after which the endpoint will be removed or stop working, and should it be in the changelog?
- [ ] Q3. `POST /Bill/approval/{idBill}`: Should the endpoint's description get a deprecation `<Warning>` to match the other deprecated endpoints in the spec?

## Evidence

- `POST /Bill/approval/{idBill}`: `info [endpoint-deprecated]`. Confirmed in the specs: `after.yaml` adds `deprecated: true` to the `post` operation (`operationId: bill_SendToApprovalBill`); no other line differs between the two files. `oasdiff breaking` reported no breaking changes.
