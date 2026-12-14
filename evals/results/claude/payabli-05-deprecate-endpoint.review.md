Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /Bill/approval/{idBill}`: The spec gives no replacement for this endpoint. Other deprecated endpoints in this spec have a `<Warning>` in their description that names a replacement, but this one's description is unchanged ("Send a bill to a user or list of users to approve."). What should clients use instead? For example, is it `PUT /Bill/approval/{idBill}` (Change bill approvers) or another endpoint?
- [ ] Q2. `POST /Bill/approval/{idBill}`: The spec gives no sunset date or removal timeline. Is there one to publish? Until it's removed, does the endpoint keep working as before?
- [ ] Q3. `POST /Bill/approval/{idBill}`: Should the description get the same `<Warning>` deprecation notice that the other deprecated endpoints have, so the API reference matches the changelog?

## Evidence

- `oasdiff breaking`: "No breaking changes to report, but the specs are different."
- `POST /Bill/approval/{idBill}`: `info [endpoint-deprecated]`. Confirmed in after.yaml: `deprecated: true` added to the `post` operation (`operationId: bill_SendToApprovalBill`). `oasdiff diff` reports only "Deprecated changed from false to true" for this endpoint; there are no other changes between the specs.
