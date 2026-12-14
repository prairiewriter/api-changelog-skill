Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /transactions/{transactionId}/user/detail`: The endpoint is removed without first being marked deprecated, and the revision names no replacement. Is there an endpoint clients should use instead to get Trustly ID verification details, and when does the removal take effect?
- [ ] Q2. `POST /accounts/tokenize`: `verifyAccount` is now required, but its schema still has `default: false` and its description still says "Default value is false." Is the requirement intended? If so, should the default and description be updated, and what value should existing clients that omitted it send to keep their current behavior?
- [ ] Q3. `GET /customers/lookup`: `errorsList` is removed from `CustomerLookupResponse` (used for both `200` and `400`). Its description said "Present only on error responses." Where do clients now find error details on a `400` from this endpoint? The `CustomerLookupResponseErrorsListItems` schema may now be unused; should it be removed too?
- [ ] Q4. `POST /accounts/verify`: The endpoint is marked deprecated with no replacement or sunset date in the spec. What should clients use instead, and is there a removal date to announce?
- [ ] Q5. `GET /eval-added/status`: Whether to announce. The path ("eval-added"), the operationId (`evalGetStatus`), and the missing tags and security suggest a test or internal endpoint. Should it be in the public changelog? Does it require authentication, and what does the `200` response body contain (the spec defines no schema)?
- [ ] Q6. `GET /countries`: Whether to announce. The new parameter is named `evalSortOrder`, which looks like a test or internal name. Should it be in the public changelog, and is this the final parameter name? Which field does it sort by?
- [ ] Q7. API version: The spec version is still `1.0.0` in the revision even though it contains breaking changes. Should the version be bumped before release, and is there a version number or release date for this changelog?

## Evidence

- `GET /transactions/{transactionId}/user/detail`: `error [api-path-removed-without-deprecation]`. Confirmed: the path is at before.yaml line 523 and is absent from after.yaml.
- `POST /accounts/tokenize`: `error [request-parameter-became-required]`. Confirmed: `required: false` (before.yaml line 207) became `required: true` (after.yaml line 207).
- `GET /customers/lookup`: `info [response-optional-property-removed]` for the `200` status and `info [response-optional-property-removed]` for the `400` status. Listed under Breaking changes because the style guide counts removed response fields as breaking. `CustomerLookupResponse` is referenced only by this endpoint in both specs.
- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed at after.yaml line 1720.
- `GET /countries`: `info [new-optional-request-parameter]`. Confirmed at after.yaml line 318 (`required: false`, enum `asc`, `desc`).
- `POST /accounts/verify`: `info [endpoint-deprecated]`. Confirmed: `deprecated: true` at after.yaml line 285. No sunset date or replacement in the spec.
- API version: `info [api-version-not-bumped]`. Not a client-facing change, so it is not in the changelog; see Q7.
