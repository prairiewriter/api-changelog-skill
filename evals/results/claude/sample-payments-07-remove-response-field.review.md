Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `Payment` schema: The spec gives no reason for removing `createdAt` (string, `date-time`), and names no replacement field. Is there a replacement clients should use to get a payment's creation time, or is that information no longer available?
- [ ] Q2. `Payment` schema: Does the server stop returning `createdAt` at the same time this spec is published, or is there a transition period clients should know about?

## Evidence

- `Payment` schema, `GET /payments`: `info [response-optional-property-removed]` (removed the optional property `items/createdAt` from the response with the `200` status)
- `Payment` schema, `POST /payments`: `info [response-optional-property-removed]` (removed the optional property `createdAt` from the response with the `201` status)
- `Payment` schema, `GET /payments/{paymentId}`: `info [response-optional-property-removed]` (removed the optional property `createdAt` from the response with the `200` status)
- Confirmed in the specs: `createdAt` is in `components/schemas/Payment` in before.yaml (lines 151–153) and absent in after.yaml; all three operations reference `Payment`. Listed as breaking, not info, because the style guide counts removed response fields as breaking: clients that read `createdAt` will no longer find it in the schema.
