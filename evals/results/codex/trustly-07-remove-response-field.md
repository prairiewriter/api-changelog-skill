## Breaking changes

- `GET /customers/lookup`: The `errorsList` response field is removed from the `200` and `400` responses. Update clients that use this field; the specs do not identify a replacement.
