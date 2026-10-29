## New

- `GET /eval-added/status`: New endpoint that returns the service status (operation ID `evalGetStatus`).

## Needs review

- `GET /eval-added/status`: The `200` response has only a description ("The service status.") and no response schema, so the shape of the status payload isn't documented. Confirm what the response body contains.
- `GET /eval-added/status`: The operation declares no `security` and no tags, and the spec has no top-level `security`. Confirm whether the endpoint is meant to be unauthenticated and which tag it belongs under.
