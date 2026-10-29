## New

- `GET /eval-added/status`: New endpoint that returns the service status (operationId `evalGetStatus`). oasdiff: `info [endpoint-added]`.

## Needs review

- `GET /eval-added/status`: The `200` response has only a description ("The service status.") and no response body schema. The spec doesn't say what the response contains, so check whether a schema is missing.
