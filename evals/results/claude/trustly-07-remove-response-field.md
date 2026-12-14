## Breaking changes

- `CustomerLookupResponse` schema: The `errorsList` response field is removed. Affects the `200` and `400` responses of `GET /customers/lookup`. Remove any client code that reads `errorsList` from these responses.
