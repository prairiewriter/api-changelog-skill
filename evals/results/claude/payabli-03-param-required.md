## Breaking changes

- `POST /Bill/approval/{idBill}`: The `autocreateUser` query parameter is now required. Send `autocreateUser` (`true` or `false`) with every request.
