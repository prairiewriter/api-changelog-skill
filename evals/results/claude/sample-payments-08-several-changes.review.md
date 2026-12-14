Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /refunds`: The endpoint is removed with no prior deprecation, and the spec names no replacement. `GET /refunds` remains, and the `RefundRequest` schema is still defined but no longer used by any operation. How should clients create refunds now? Is the removal intentional?
- [ ] Q2. `GET /payments`: `limit` is now required, but the spec gives no default and doesn't say what happens to requests without it. What should we tell existing clients that omit `limit`?
- [ ] Q3. `Payment` schema: `createdAt` is removed from the response with no replacement named. Is there another field or way to get the payment's creation time?
- [ ] Q4. `GET /payments/{paymentId}`: The endpoint is marked `deprecated`, but the spec gives no replacement and no sunset date. What should clients use instead, and when will it be removed?
- [ ] Q5. `GET /eval-added/status` and the `evalSortOrder` query parameter on `GET /payments`: The `eval` prefix in both names suggests test or evaluation additions. Should these be in the public changelog? Also, `GET /eval-added/status` defines no response body schema; is one planned?
- [ ] Q6. `info` block: oasdiff reports that the API has breaking changes but `info.version` is still `1.0.0`. Should the version be bumped before release, and should the changelog carry a version number?

## Evidence

- `POST /refunds`: `error [api-removed-without-deprecation]`
- `GET /payments` (`limit`): `error [request-parameter-became-required]`
- `Payment` schema (`createdAt`): `info [response-optional-property-removed]` on `GET /payments` (200, `items/createdAt`), `POST /payments` (201), and `GET /payments/{paymentId}` (200). Listed as breaking because the style guide counts removed response fields as breaking.
- `GET /eval-added/status`: `info [endpoint-added]`
- `GET /payments` (`evalSortOrder`): `info [new-optional-request-parameter]`
- `GET /payments/{paymentId}`: `info [endpoint-deprecated]`
- `info`: `info [api-version-not-bumped]`. Not a client-facing change, so it isn't in the changelog; see Q6.
