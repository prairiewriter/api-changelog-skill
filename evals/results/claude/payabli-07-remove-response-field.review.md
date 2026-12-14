Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /Bill/approval/{idBill}/{approved}`: In the base spec, `responseData` held the bill identifier on success and the error reason on failure. The revision gives no reason for removing it and names no replacement. Should clients use the `idBill` path parameter they sent to identify the bill, or is there another field? Where should clients now find the failure reason (only `responseText`)?
- [ ] Q2. `GET /Bill/approval/{idBill}/{approved}`: Does the server stop returning `responseData` in this release, or does the spec now just stop documenting it? If it is still returned for a transition period, the entry may belong under Deprecated instead, with a removal date.
- [ ] Q3. `ModifyApprovalBillResponse` schema: This sibling schema (same description of `responseData`) still has `responseData` in the revision. Is keeping it there intentional, or should it also be removed? Confirm this changelog should cover only `SetApprovedBillResponse`.

## Evidence

- `GET /Bill/approval/{idBill}/{approved}`: `info [response-optional-property-removed]` ("removed the optional property `responseData` from the response with the `200` status"). Confirmed in the specs: `SetApprovedBillResponse` has `responseData` (type `integer`) at before.yaml:38085 and lacks it in after.yaml:38078-38088. The schema is referenced only by this operation's `200` response (line 11633 in both files), so no other endpoints are affected. Listed under Breaking changes, not as info, because the style guide counts removed response fields as breaking: clients that read `responseData` will no longer find it in the documented response.
