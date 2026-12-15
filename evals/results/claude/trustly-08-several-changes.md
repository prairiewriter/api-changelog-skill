## Breaking changes

- `POST /accounts/tokenize`: The `verifyAccount` query parameter is now required. Send `verifyAccount` with every request.
- `GET /transactions/{transactionId}/user/detail`: This endpoint is removed.
- `GET /customers/lookup`: The `errorsList` property is removed from the `CustomerLookupResponse` schema, which is returned for both the `200` and `400` responses. Stop reading `errorsList` from these responses.

## New

- `GET /countries`: New optional `evalSortOrder` query parameter sets the sort order of the results. Allowed values: `asc`, `desc`.
- `GET /eval-added/status`: New endpoint that returns the service status.

## Deprecated

- `POST /accounts/verify`: This endpoint is deprecated.
