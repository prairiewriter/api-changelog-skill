## New

- `GET /eval-added/status`: New endpoint that returns the service status (operation ID `evalGetStatus`). It takes no parameters and returns `200` on success.

## Needs review

- `GET /eval-added/status`: The `200` response has a description ("The service status.") but no response body schema, so the spec doesn't say what the response contains.
- `GET /eval-added/status`: The operation declares no `security` requirement, and the spec has no top-level `security`. Other operations declare `security` per operation (329 in `after.yaml`). Confirm whether this endpoint really needs no authentication or is missing its `security` block.
- `GET /eval-added/status`: The operation has no tags, so it won't appear under any existing API group in generated docs.
