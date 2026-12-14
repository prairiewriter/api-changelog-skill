Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `POST /accounts/tokenize`: The `verifyAccount` parameter is now required, while its description says the default value is false. Should clients send a value explicitly, and what value should they use to preserve the prior default behavior?
- [ ] Q2. `GET /transactions/{transactionId}/user/detail`: The endpoint was removed and the spec names no replacement. Is there a replacement endpoint clients should use?
- [ ] Q3. `GET /customers/lookup`: The `errorsList` property is removed from both the `200` and `400` responses, and the spec names no replacement. Is there a replacement clients should use?
- [ ] Q4. `GET /eval-added/status`: The path contains `eval-added`, which may indicate an evaluation or test endpoint. Should it appear in the public changelog?
- [ ] Q5. API version: Breaking changes are present, but the revision remains at `1.0.0`. Should the API version be updated for this release?

## Evidence

- `POST /accounts/tokenize`: `error [request-parameter-became-required]`
- `GET /transactions/{transactionId}/user/detail`: `error [api-path-removed-without-deprecation]`
- `GET /customers/lookup`: `info [response-optional-property-removed]` on both the `200` and `400` responses. Listed as breaking because the style guide treats removed response fields as breaking.
- `POST /accounts/verify`: `info [endpoint-deprecated]`
- `GET /countries`: `info [new-optional-request-parameter]`
- `GET /eval-added/status`: `info [endpoint-added]`
- API version: `info [api-version-not-bumped]`
