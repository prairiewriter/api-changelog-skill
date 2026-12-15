Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /Bill/approval/{idBill}/{approved}`: The spec removes `responseData` from `SetApprovedBillResponse` without a reason or replacement. In the base spec, `responseData` held the bill identifier on success, or the error reason on failure. Is there a replacement clients should use for either value (for example, is the bill ID available elsewhere, or is the error reason now only in `responseText`)?
- [ ] Q2. `GET /Bill/approval/{idBill}/{approved}`: Does the server stop returning `responseData`, or is this a spec-only correction to match existing behavior? This decides whether the entry belongs under Breaking changes.
- [ ] Q3. `ModifyApprovalBillResponse` schema: This similar schema still has `responseData` in the revision. Is that intended, or should it change too?

## Evidence

- `GET /Bill/approval/{idBill}/{approved}`: `info [response-optional-property-removed]`. oasdiff reports: "removed the optional property `responseData` from the response with the `200` status". Confirmed in the specs: `SetApprovedBillResponse` has `responseData` (type `integer`) in before.yaml and not in after.yaml. `SetApprovedBillResponse` is referenced only by this endpoint's `200` response. Listed as breaking, not info, because the style guide counts removed response fields as breaking: clients that read `responseData` will no longer find it in the documented response.
