Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /Bill/approval/{idBill}/{approved}`: The `responseData` field, previously described as containing the bill identifier on success or the error reason on failure, was removed. Is there a replacement field or another documented way for clients to obtain this information?

## Evidence

- `GET /Bill/approval/{idBill}/{approved}`: `info [response-optional-property-removed]`. The optional `responseData` property was removed from the schema `SetApprovedBillResponse` used by the `200` response. Listed under Breaking changes because the style guide classifies removed response fields as breaking.