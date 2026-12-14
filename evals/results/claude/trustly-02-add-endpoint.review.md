Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /eval-added/status`: The path segment "eval-added" reads like a test or evaluation name, not a public resource. Should this endpoint be in the public changelog, and is this the final path?
- [ ] Q2. `GET /eval-added/status`: The spec defines only a `200` response with the description "The service status." and no response body schema, no tag, and no `security` requirement (the spec has no global `security` either). What does the response body contain, and what authentication does the endpoint require?

## Evidence

- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed in after.yaml (operationId `evalGetStatus`, summary "Get service status"); the path is absent from before.yaml. oasdiff breaking reported no breaking changes.
