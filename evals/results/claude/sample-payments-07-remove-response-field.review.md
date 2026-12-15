Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `Payment` schema: The spec gives no reason for removing `createdAt` (`string`, `format: date-time`) and names no replacement field. Is there a replacement clients should use to get a payment's creation time, and should the changelog point to it?
- [ ] Q2. `Payment` schema: Is the removal effective immediately in this release, or will the server keep returning `createdAt` for a transition period? Should it have been marked `deprecated` first?

## Evidence

- `GET /payments`: `info [response-optional-property-removed]` — removed the optional property `items/createdAt` from the response with the `200` status.
- `POST /payments`: `info [response-optional-property-removed]` — removed the optional property `createdAt` from the response with the `201` status.
- `GET /payments/{paymentId}`: `info [response-optional-property-removed]` — removed the optional property `createdAt` from the response with the `200` status.
- All three come from one change: `createdAt` is deleted from `components/schemas/Payment` (before.yaml lines 151–153), which all three responses reference. Grouped as one `Payment` schema entry.
- Classification: oasdiff reports these as `info`, and `oasdiff breaking` reported no breaking changes. Listed under Breaking changes because the style guide counts removed response fields as breaking: clients that read or require `createdAt` will no longer find it in the spec.
