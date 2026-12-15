Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /Bill/approval/{idBill}/{approved}`: What replaces the removed `responseData` property, if anything, and what should clients use instead?
- [ ] Q2. `GET /eval-added/status`: The path contains `eval`. Is this endpoint intended for the public changelog?
- [ ] Q3. API version: Oasdiff reports a breaking change while the spec version remains `1.0.0`. Is the version intentional, or should it be updated?

## Evidence

- `POST /Bill/approval/{idBill}`: `error [request-parameter-became-required]`
- `GET /v2/templates/{uuid}/versions/{versionUuid}`: `error [api-path-removed-without-deprecation]`
- `GET /Bill/approval/{idBill}/{approved}`: `info [response-optional-property-removed]`; listed as breaking because the style guide treats removed response fields as breaking.
- `GET /Bill/approval/{idBill}/{approved}`: `info [new-optional-request-parameter]`
- `GET /Bill/attachedFileFromBill/{idBill}/{filename}`: `info [endpoint-deprecated]`
- `GET /eval-added/status`: `info [endpoint-added]`
- API version: `info [api-version-not-bumped]`; the version remains `1.0.0` while oasdiff detects a breaking change.