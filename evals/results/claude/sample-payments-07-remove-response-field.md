## Breaking changes

- `Payment` schema: The `createdAt` response field is removed. Affects `GET /payments`, `POST /payments`, and `GET /payments/{paymentId}`. Remove any dependency on `createdAt` in payment responses.
