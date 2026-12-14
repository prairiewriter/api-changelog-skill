## Breaking changes

- `Payment` schema: The `createdAt` response field is removed. Affects `GET /payments`, `POST /payments`, and `GET /payments/{paymentId}`. Update clients that read `createdAt` from these responses.
