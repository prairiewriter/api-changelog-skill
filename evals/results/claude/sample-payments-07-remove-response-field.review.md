Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `Payment` schema: The spec gives no reason for removing `createdAt` and names no replacement field. Is there another field or endpoint clients should use to get a payment's creation time? If so, the changelog entry should name it.
- [ ] Q2. `Payment` schema: Does the server stop returning `createdAt` in these responses as of this release, or does it keep sending it for a transition period? The spec only shows that the field is removed from the schema.

## Evidence

- `Payment` schema, `createdAt` removed (`before.yaml` line 151; absent in `after.yaml`). oasdiff reported it once per affected operation:
  - `GET /payments`: `info [response-optional-property-removed]`, "removed the optional property `items/createdAt` from the response with the `200` status"
  - `POST /payments`: `info [response-optional-property-removed]`, "removed the optional property `createdAt` from the response with the `201` status"
  - `GET /payments/{paymentId}`: `info [response-optional-property-removed]`, "removed the optional property `createdAt` from the response with the `200` status"
- Classification: oasdiff rates this `info`, and `oasdiff breaking` reported "No breaking changes to report". Listed under Breaking changes because the style guide counts removed response fields as breaking: clients that read `createdAt` will no longer find it in the schema.
- Combined the three oasdiff items into one entry because all three come from the same change to the shared `Payment` schema, which each of the three operations references.
- No other changes reported by oasdiff. No `x-internal`, beta, or deprecation markers found in either spec.
