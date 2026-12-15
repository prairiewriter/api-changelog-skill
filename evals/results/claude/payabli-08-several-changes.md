## Breaking changes

- `POST /Bill/approval/{idBill}`: The `autocreateUser` query parameter is now required. Send `autocreateUser` with every request.
- `GET /v2/templates/{uuid}/versions/{versionUuid}`: This endpoint is removed.
- `GET /Bill/approval/{idBill}/{approved}`: The `responseData` field is removed from the `200` response (`SetApprovedBillResponse` schema).

## New

- `GET /eval-added/status`: New endpoint that returns the service status.
- `GET /Bill/approval/{idBill}/{approved}`: New optional `evalSortOrder` query parameter sets the sort order. Accepted values are `asc` and `desc`.

## Deprecated

- `GET /Bill/attachedFileFromBill/{idBill}/{filename}`: This endpoint is deprecated.
