Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: The `limit` query parameter is now required. What should clients do if they do not have a suitable limit value?
- [ ] Q2. `POST /refunds`: What replaces this endpoint for clients that create refunds?
- [ ] Q3. `GET /eval-added/status`: The path contains "eval". Should this endpoint be included in the public changelog?
- [ ] Q4. `GET /payments/{paymentId}`: Is there a sunset date or replacement for this deprecated endpoint?`n- [ ] Q5. API version: The specs retain version `1.0.0` despite breaking changes. Is that the intended versioning policy?

## Evidence

- `GET /payments`: `error [request-parameter-became-required]`
- `POST /refunds`: `error [api-removed-without-deprecation]`
- `GET /eval-added/status`: `info [endpoint-added]`
- `GET /payments`: `info [new-optional-request-parameter]`
- `GET /payments`: `info [response-optional-property-removed]`. Listed as breaking because the style guide counts removed response fields as breaking.
- `POST /payments`: `info [response-optional-property-removed]`. Listed as breaking because the style guide counts removed response fields as breaking.
- `GET /payments/{paymentId}`: `info [endpoint-deprecated]`
- `GET /payments/{paymentId}`: `info [response-optional-property-removed]`. Listed as breaking because the style guide counts removed response fields as breaking.
- API version: `info [api-version-not-bumped]`. The version remains `1.0.0` despite breaking changes; confirm the intended versioning policy.

