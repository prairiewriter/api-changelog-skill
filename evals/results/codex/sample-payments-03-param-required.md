## Breaking changes

- `GET /payments`: The `limit` query parameter is now required. Send `limit` with every request; its value must be an integer from 1 to 100.
