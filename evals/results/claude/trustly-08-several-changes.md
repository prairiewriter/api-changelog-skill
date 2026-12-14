## Breaking changes

- `GET /transactions/{transactionId}/user/detail`: This endpoint is removed.
- `POST /accounts/tokenize`: The `verifyAccount` query parameter is now required. Send `verifyAccount` with every request.
- `GET /customers/lookup`: The `errorsList` property is removed from the `CustomerLookupResponse` schema, which is used by the `200` and `400` responses.

## New

- `GET /eval-added/status`: New endpoint that returns the service status.
- `GET /countries`: New optional `evalSortOrder` query parameter sets the sort order of the results. Allowed values: `asc`, `desc`.

## Deprecated

- `POST /accounts/verify`: This endpoint is deprecated.
