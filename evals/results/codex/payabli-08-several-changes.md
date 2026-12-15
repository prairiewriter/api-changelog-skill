## Breaking changes

- `POST /Bill/approval/{idBill}`: The `autocreateUser` query parameter is now required. Send `autocreateUser` with every request.
- `GET /v2/templates/{uuid}/versions/{versionUuid}`: This endpoint has been removed.
- `GET /Bill/approval/{idBill}/{approved}`: The optional `responseData` property is removed from the `200` response.

## New

- `GET /Bill/approval/{idBill}/{approved}`: The optional `evalSortOrder` query parameter is added.
- `GET /eval-added/status`: New endpoint.

## Deprecated

- `GET /Bill/attachedFileFromBill/{idBill}/{filename}`: This endpoint is deprecated.