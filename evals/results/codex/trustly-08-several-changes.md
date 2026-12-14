## Breaking changes

- `POST /accounts/tokenize`: The `verifyAccount` query parameter is now required. Send `verifyAccount` with every request.
- `GET /transactions/{transactionId}/user/detail`: This endpoint has been removed.
- `GET /customers/lookup`: The `errorsList` response property is removed from the `200` and `400` responses.

## New

- `GET /countries`: Adds the optional `evalSortOrder` query parameter.
- `GET /eval-added/status`: New endpoint.

## Deprecated

- `POST /accounts/verify`: This endpoint is deprecated.
