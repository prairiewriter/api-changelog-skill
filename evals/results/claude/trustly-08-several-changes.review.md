Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /accounts/tokenize`: `verifyAccount` is now `required: true`, but its schema still has `default: false` and its description still says "Default value is false." Which is correct? If the parameter is truly required, the description and default should be updated; if not, the `required` change may be a mistake.
- [ ] Q2. `GET /transactions/{transactionId}/user/detail`: The endpoint was removed without first being marked deprecated. What should clients use instead to retrieve user verification details? Is there a removal date to publish?
- [ ] Q3. `GET /customers/lookup`: `errorsList` was removed from `CustomerLookupResponse` (its description said "Present only on error responses."). How are errors reported in the `400` response now? The now-unused `CustomerLookupResponseErrorsListItems` schema is still in the spec; should it be removed?
- [ ] Q4. `POST /accounts/verify`: The spec marks this endpoint deprecated but names no replacement or sunset date. Is there a replacement (for example, `POST /accounts/tokenize` with `verifyAccount=true`) and a sunset date to publish?
- [ ] Q5. `GET /eval-added/status`: The path and `operationId` (`evalGetStatus`) use an "eval" prefix, the operation has no tags, no security requirement, and no response schema. Is this an internal or test endpoint? Should it be in the public changelog?
- [ ] Q6. `GET /countries`: The new `evalSortOrder` parameter also uses an "eval" prefix. Is it public, and is this its final name? Which field are results sorted by?
- [ ] Q7. API version: The spec has breaking changes but `info.version` is still `1.0.0`. Should the version be bumped, and is there a version number or release date to put on this changelog?

## Evidence

- `POST /accounts/tokenize`: `error [request-parameter-became-required]`. Confirmed: `required: false` in before.yaml, `required: true` in after.yaml.
- `GET /transactions/{transactionId}/user/detail`: `error [api-path-removed-without-deprecation]`. Confirmed: present in before.yaml, absent from after.yaml.
- `GET /customers/lookup`: `info [response-optional-property-removed]` for both the `200` and `400` responses. Listed as breaking because the style guide counts removed response fields as breaking. Confirmed: `errorsList` is in `CustomerLookupResponse` in before.yaml and not in after.yaml. `CustomerLookupResponse` is referenced only by `GET /customers/lookup`.
- `GET /countries`: `info [new-optional-request-parameter]`. Confirmed: `evalSortOrder` (`required: false`, enum `asc`/`desc`) added in after.yaml.
- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed: present only in after.yaml.
- `POST /accounts/verify`: `info [endpoint-deprecated]`. Confirmed: `deprecated: true` added in after.yaml; no sunset date in the spec.
- API version: `info [api-version-not-bumped]`. Not a client-facing change, so not in the changelog; see Q7.
