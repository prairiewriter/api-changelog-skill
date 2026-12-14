## Breaking changes

- `GET /Bill/approval/{idBill}/{approved}`: The optional `responseData` field is removed from the `200` response (`SetApprovedBillResponse` schema). Stop reading `responseData` from this response.
