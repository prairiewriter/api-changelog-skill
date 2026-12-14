## Breaking changes

- `GET /customers/lookup`: The optional `errorsList` response property is removed from the `200` and `400` responses. Update clients that use this property.
