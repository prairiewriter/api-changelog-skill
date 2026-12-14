## Breaking changes

- `POST /Bill/approval/{idBill}`: The `autocreateUser` query parameter is now required. Send `autocreateUser` with every request.
- `GET /Bill/approval/{idBill}/{approved}`: The `responseData` field is removed from the `200` response (`SetApprovedBillResponse` schema). Update any code that reads `responseData` from this response.
- `GET /v2/templates/{uuid}/versions/{versionUuid}`: This endpoint is removed.

## New

- `GET /eval-added/status`: New endpoint. Gets the service status.
- `GET /Bill/approval/{idBill}/{approved}`: New optional `evalSortOrder` query parameter sets the sort order for the results. Accepted values: `asc`, `desc`.

## Deprecated

- `GET /Bill/attachedFileFromBill/{idBill}/{filename}`: This endpoint is deprecated.
