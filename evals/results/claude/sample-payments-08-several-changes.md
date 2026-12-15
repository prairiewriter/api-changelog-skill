## Breaking changes

- `POST /refunds`: Removed. This endpoint is no longer in the API.
- `GET /payments`: The `limit` query parameter is now required. Send `limit` with every request.
- `Payment` schema: The `createdAt` response field is removed. Affects `GET /payments`, `POST /payments`, and `GET /payments/{paymentId}`.

## New

- `GET /eval-added/status`: New endpoint that gets the service status.
- `GET /payments`: New optional `evalSortOrder` query parameter sets the sort order for the results. Accepted values are `asc` and `desc`.

## Deprecated

- `GET /payments/{paymentId}`: Deprecated.
