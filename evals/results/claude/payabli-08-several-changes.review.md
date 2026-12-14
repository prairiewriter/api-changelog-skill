Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /Bill/approval/{idBill}`: `autocreateUser` is now required but still has `default: false` in the spec. A default on a required parameter is contradictory. Is the parameter meant to be required, and what happens to requests that omit it? Is there a date when this takes effect?
- [ ] Q2. `GET /Bill/approval/{idBill}/{approved}`: `responseData` is removed from `SetApprovedBillResponse`. It used to hold the bill identifier on success, or the error reason on failure. Where should clients get that information now? Does the server stop returning the field, or is only the documentation changing?
- [ ] Q3. `GET /v2/templates/{uuid}/versions/{versionUuid}`: The endpoint is removed without a prior deprecation. Is there a replacement for retrieving a specific template version? `GET /v2/templates/{uuid}` remains in the spec, but nothing says it returns version content. When is the endpoint removed?
- [ ] Q4. `GET /eval-added/status`: The path contains "eval-added", the operation has no tag, no description, no `security` requirement, and no response schema. It looks like a test or internal endpoint. Should it be in the public changelog at all? If yes, what does it return and does it require authentication?
- [ ] Q5. `GET /Bill/approval/{idBill}/{approved}`: The new `evalSortOrder` parameter has "eval" in its name, and this endpoint approves or disapproves a single bill, so "sort order for the results" is unclear. Is this parameter public, and what does it sort? Should it be in the public changelog?
- [ ] Q6. `GET /Bill/attachedFileFromBill/{idBill}/{filename}`: The `get` operation is marked deprecated, with no sunset date or replacement in the spec. The `delete` operation on the same path is not deprecated. Is there a replacement for retrieving bill attachments, and a removal date?
- [ ] Q7. Spec `info.version`: oasdiff reports breaking changes but the version is still `1.0.0`. Should the version be bumped before release? (Not in the changelog; no version number added.)

## Evidence

- `POST /Bill/approval/{idBill}`: `error [request-parameter-became-required]`. Confirmed: `required: false` in before.yaml, `required: true` in after.yaml.
- `GET /Bill/approval/{idBill}/{approved}` (`responseData` removed): `info [response-optional-property-removed]`. Listed as breaking because the style guide counts removed response fields as breaking. `SetApprovedBillResponse` is used only by this endpoint.
- `GET /v2/templates/{uuid}/versions/{versionUuid}`: `error [api-path-removed-without-deprecation]`. Confirmed: path present in before.yaml, absent in after.yaml.
- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed in after.yaml. Kept in the changelog pending Q4.
- `GET /Bill/approval/{idBill}/{approved}` (`evalSortOrder`): `info [new-optional-request-parameter]`. Confirmed in after.yaml with enum `asc`, `desc`. Kept in the changelog pending Q5.
- `GET /Bill/attachedFileFromBill/{idBill}/{filename}`: `info [endpoint-deprecated]`. Confirmed: `deprecated: true` on the `get` operation in after.yaml only.
- Spec version: `info [api-version-not-bumped]`. Not an API change, so left out of the changelog; see Q7.
