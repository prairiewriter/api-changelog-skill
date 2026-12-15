Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /Bill/approval/{idBill}`: `autocreateUser` is now required but still declares `default: false`, which is contradictory for a required parameter. Is the change to required intentional? If so, should the default be removed, and what happens to requests that omit it?
- [ ] Q2. `GET /v2/templates/{uuid}/versions/{versionUuid}`: The endpoint is removed without a prior deprecation, and the revision names no replacement for retrieving a specific template version. Is there a replacement clients should use, and when does the removal take effect?
- [ ] Q3. `GET /Bill/approval/{idBill}/{approved}`: `responseData` (the bill identifier on success, or the error reason on failure) is removed from `SetApprovedBillResponse`. Is the removal intentional, and is there another field clients should read instead?
- [ ] Q4. `GET /Bill/approval/{idBill}/{approved}`: The new `evalSortOrder` parameter is described as "Sort order for the results", but this endpoint approves or disapproves a single bill and returns no list. What does it sort? The `eval` prefix also suggests a test artifact. Should it be in the public changelog?
- [ ] Q5. `GET /eval-added/status`: Whether to announce. The path starts with `eval-added`, the operation has no tags, no description, no `security`, and its `200` response has no schema. This looks like a test or internal endpoint. Should it be in the public changelog? If yes, what does the response contain and what authentication does it need?
- [ ] Q6. `GET /Bill/attachedFileFromBill/{idBill}/{filename}`: The endpoint is marked `deprecated: true` with no replacement, sunset date, or deprecation notice in the description. What should clients use instead, and is there a removal date? Note that the `delete` operation on the same path isn't deprecated.
- [ ] Q7. `info.version`: The spec has breaking changes but the version is still `1.0.0`. Should the version be bumped for this release?

## Evidence

- `POST /Bill/approval/{idBill}`: `error [request-parameter-became-required]`. Confirmed: `required: false` in before.yaml, `required: true` in after.yaml.
- `GET /v2/templates/{uuid}/versions/{versionUuid}`: `error [api-path-removed-without-deprecation]`. Confirmed: path (`boardingTemplates_GetTemplateVersion`) present in before.yaml, absent in after.yaml.
- `GET /Bill/approval/{idBill}/{approved}` (`responseData` removed): `info [response-optional-property-removed]`. Confirmed in `SetApprovedBillResponse`, which only this operation references. Listed as breaking because the style guide counts removed response fields as breaking.
- `GET /Bill/approval/{idBill}/{approved}` (`evalSortOrder`): `info [new-optional-request-parameter]`. Confirmed in after.yaml.
- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed in after.yaml (`evalGetStatus`).
- `GET /Bill/attachedFileFromBill/{idBill}/{filename}`: `info [endpoint-deprecated]`. Confirmed: `deprecated: true` added to `bill_getAttachedFromBill` in after.yaml.
- `info`: `info [api-version-not-bumped]`. Not a client-facing change, so it's not in the changelog; see Q7.
