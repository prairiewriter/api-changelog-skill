Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /Bill/approval/{idBill}/{approved}`: Is there a replacement for `responseData`, or other migration guidance clients should follow?
- [ ] Q2. `GET /Bill/approval/{idBill}/{approved}`: Does removing `responseData` from the documented `200` response reflect a runtime behavior change, and should any additional client action be documented?

## Evidence

- `GET /Bill/approval/{idBill}/{approved}`: `info [response-optional-property-removed]`. Listed as breaking because the style guide treats removed response fields as breaking. The `SetApprovedBillResponse` schema defines `responseData` as optional in `before.yaml`; it is absent in `after.yaml`.
