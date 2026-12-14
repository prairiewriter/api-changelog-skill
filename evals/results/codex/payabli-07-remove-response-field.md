## Breaking changes

- `GET /Bill/approval/{idBill}/{approved}`: The optional `responseData` field is removed from the `200` response. Update clients that read this field; the specs do not identify a replacement.