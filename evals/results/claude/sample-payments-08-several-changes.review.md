Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /refunds`: The endpoint is removed without a prior deprecation, and the spec names no replacement. Is there another way for clients to create refunds? The `RefundRequest` schema is still defined but no longer used by any operation. Should it be removed too?
- [ ] Q2. `GET /payments`: `limit` is now required. What should clients send to get the previous default behavior, and what does the server do with requests that omit it?
- [ ] Q3. `Payment` schema: The spec gives no reason for removing `createdAt` and names no replacement. Is there a field clients should use instead?
- [ ] Q4. `GET /payments/{paymentId}`: The spec marks this endpoint deprecated but gives no replacement and no sunset date. What should clients use instead, and when will it be removed?
- [ ] Q5. `GET /eval-added/status`: The path starts with "eval", which looks like a test or internal endpoint. Should it be in the public changelog? Its `200` response has no schema; what does it return?
- [ ] Q6. `GET /payments`: The `evalSortOrder` parameter name starts with "eval", which looks like a test or internal parameter. Should it be in the public changelog? What is the default sort order when it's omitted, and which field does it sort by?
- [ ] Q7. API version: `info.version` is still `1.0.0` even though this revision has breaking changes. Will the version be bumped for this release?

## Evidence

- `POST /refunds`: `error [api-removed-without-deprecation]`. Confirmed: the `post` operation (`createRefund`) under `/refunds` is in before.yaml and not in after.yaml; `GET /refunds` remains.
- `GET /payments` (`limit`): `error [request-parameter-became-required]`. Confirmed: `required: false` in before.yaml, `required: true` in after.yaml.
- `Payment` schema (`createdAt`): `info [response-optional-property-removed]`, reported three times: `GET /payments` (`items/createdAt`, `200`), `POST /payments` (`201`), and `GET /payments/{paymentId}` (`200`). Confirmed: `createdAt` (string, date-time) is in the `Payment` schema in before.yaml and not in after.yaml. Listed as breaking because the style guide counts removed response fields as breaking.
- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed in after.yaml.
- `GET /payments` (`evalSortOrder`): `info [new-optional-request-parameter]`. Confirmed in after.yaml, enum `asc`, `desc`.
- `GET /payments/{paymentId}`: `info [endpoint-deprecated]`. Confirmed: `deprecated: true` added in after.yaml.
- API version: `info [api-version-not-bumped]`. Not a client-facing change, so it's not in the changelog; see Q7.
