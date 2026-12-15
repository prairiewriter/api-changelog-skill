## Breaking changes

- `GET /payments`: The `createdAt` response field is removed from each payment in the `200` response.
- `POST /payments`: The `createdAt` response field is removed from the `201` response.
- `GET /payments/{paymentId}`: The `createdAt` response field is removed from the `200` response.