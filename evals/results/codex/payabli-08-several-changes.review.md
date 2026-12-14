Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `POST /Bill/approval/{idBill}`: The spec makes `autocreateUser` required but gives no migration timing. When does this requirement take effect for clients?
- [ ] Q2. `GET /v2/templates/{uuid}/versions/{versionUuid}`: The endpoint was removed without a replacement named in the spec. What should clients use instead, if anything?
- [ ] Q3. `GET /Bill/approval/{idBill}/{approved}`: The spec removes `responseData` from the `200` response but does not describe the new response shape. What should clients expect instead?
- [ ] Q4. `GET /Bill/attachedFileFromBill/{idBill}/{filename}`: The endpoint is deprecated, but the spec gives no sunset date or replacement. Is there a planned sunset date or replacement to communicate?
- [ ] Q5. `GET /eval-added/status`: The path and operation ID contain `eval`. Should this endpoint be included in the public changelog?
- [ ] Q6. API version: oasdiff reports that a breaking change was detected while the version remains `1.0.0`. Is this version intentional?

## Evidence

- `POST /Bill/approval/{idBill}`: `error [request-parameter-became-required]`
- `GET /v2/templates/{uuid}/versions/{versionUuid}`: `error [api-path-removed-without-deprecation]`
- API version: `info [api-version-not-bumped]`
- `GET /Bill/approval/{idBill}/{approved}`: `info [new-optional-request-parameter]`
- `GET /Bill/approval/{idBill}/{approved}`: `info [response-optional-property-removed]`. Listed under Breaking changes because the style guide classifies removed response fields as breaking.
- `GET /Bill/attachedFileFromBill/{idBill}/{filename}`: `info [endpoint-deprecated]`
- `GET /eval-added/status`: `info [endpoint-added]`. The path and operation ID suggest this may be evaluation-only, so confirm whether it belongs in the public changelog.
