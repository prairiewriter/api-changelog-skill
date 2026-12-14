## Breaking changes

- `GET /Bill/approval/{idBill}/{approved}`: The `responseData` field is removed from the `200` response (`SetApprovedBillResponse` schema). Remove any dependency on `responseData` in this response.
