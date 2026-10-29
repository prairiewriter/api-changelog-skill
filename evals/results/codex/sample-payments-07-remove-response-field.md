## Breaking changes

- `Payment` schema: The optional `createdAt` response field is removed (`info [response-optional-property-removed]`). This affects `GET /payments` (each item), `POST /payments`, and `GET /payments/{paymentId}`. Clients should stop relying on `createdAt` in these responses.

## Needs review

Nothing to review.
