Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /Bill/approval/{idBill}/{approved}` (`SetApprovedBillResponse`): The spec gives no reason for removing `responseData` and names no replacement. In the base spec, `responseData` held the bill identifier on success. Should clients get the bill ID some other way, for example from the `idBill` path parameter they sent? Is there anything clients should use instead?
- [ ] Q2. `GET /Bill/approval/{idBill}/{approved}`: Is this a change to what the API returns, or only a fix to the spec so that it matches what the server already returned? If the server never returned `responseData`, the entry may be better worded as a documentation correction than as a breaking change.

## Evidence

- `GET /Bill/approval/{idBill}/{approved}`: `info [response-optional-property-removed]`, reported as "removed the optional property `responseData` from the response with the `200` status". `oasdiff breaking` reported "No breaking changes to report". Listed under Breaking changes because the style guide counts removed response fields as breaking. Clients that read `responseData` lose that value.
  - Checked against the specs: in `before.yaml`, `SetApprovedBillResponse` (line 38078) has `responseData` (`type: integer`, optional; `required` lists only `responseText`). In `after.yaml` the property is gone and `isSuccess` and `responseText` are unchanged. `SetApprovedBillResponse` is referenced only by this endpoint's `200` response (line 11633 in both files), so no other endpoints are affected.
  - A text diff of the two files shows no other differences.
