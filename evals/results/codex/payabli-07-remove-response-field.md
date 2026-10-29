## Breaking changes

- `GET /Bill/approval/{idBill}/{approved}`: The optional `responseData` field is removed from the `200` response (`info [response-optional-property-removed]`). Clients that read this field must stop relying on it; the revised spec does not specify a replacement.

## Needs review

- `GET /Bill/approval/{idBill}/{approved}`: Confirm how clients should obtain the bill identifier that the base spec described in `responseData`.
