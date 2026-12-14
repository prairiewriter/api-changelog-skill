## Breaking changes

- `CustomerLookupResponse` schema: The `errorsList` response field is removed. Affects `GET /customers/lookup` (`200` and `400` responses). Stop reading `errorsList` from these responses.
