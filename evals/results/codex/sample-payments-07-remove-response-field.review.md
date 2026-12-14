Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`, `POST /payments`, and `GET /payments/{paymentId}`: The `createdAt` response field has been removed, and the specs name no replacement. Is there a replacement field or migration guidance clients should use?

## Evidence

- `GET /payments`: `info [response-optional-property-removed]` — removed `items/createdAt` from the `200` response. Listed as breaking because the style guide counts removed response fields as breaking.
- `POST /payments`: `info [response-optional-property-removed]` — removed `createdAt` from the `201` response. Listed as breaking because the style guide counts removed response fields as breaking.
- `GET /payments/{paymentId}`: `info [response-optional-property-removed]` — removed `createdAt` from the `200` response. Listed as breaking because the style guide counts removed response fields as breaking.
