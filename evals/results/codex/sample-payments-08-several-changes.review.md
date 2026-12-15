Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `POST /refunds`: The endpoint was removed without deprecation, and the spec names no replacement. Is there a replacement clients should use?
- [ ] Q2. `GET /payments`: The `/eval-added/status` path and `evalSortOrder` parameter name look evaluation-specific. Should either be included in the public changelog?
- [ ] Q3. `GET /payments`, `POST /payments`, and `GET /payments/{paymentId}`: The `createdAt` response field was removed, and the spec names no replacement. Is there a replacement clients should use?

## Evidence

- `GET /payments`: `error [request-parameter-became-required]`
- `POST /refunds`: `error [api-removed-without-deprecation]`
- `GET /eval-added/status`: `info [endpoint-added]`. Flagged for public announcement review because its path looks evaluation-specific.
- `GET /payments`: `info [new-optional-request-parameter]`. Flagged for public announcement review because the parameter name looks evaluation-specific.
- `GET /payments`: `info [response-optional-property-removed]`. Listed as breaking because the style guide counts removed response fields as breaking.
- `POST /payments`: `info [response-optional-property-removed]`. Listed as breaking because the style guide counts removed response fields as breaking.
- `GET /payments/{paymentId}`: `info [endpoint-deprecated]`
- `GET /payments/{paymentId}`: `info [response-optional-property-removed]`. Listed as breaking because the style guide counts removed response fields as breaking.
- API version: `info [api-version-not-bumped]`; the breaking changes were detected while the version remains `1.0.0`.
