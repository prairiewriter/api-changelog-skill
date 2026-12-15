## Breaking changes

- `POST /accounts/tokenize`: The `verifyAccount` query parameter is now required. Send `verifyAccount` with every request.
- `GET /transactions/{transactionId}/user/detail`: The endpoint is removed.
- `GET /customers/lookup`: The `errorsList` response property is removed from the `200` and `400` responses.

## New

- `GET /countries`: The optional `evalSortOrder` query parameter is added.
- `GET /eval-added/status`: New endpoint.

## Deprecated

- `POST /accounts/verify`: The endpoint is deprecated.
