Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /eval-added/status`: The path segment "eval-added" and the operationId `evalGetStatus` suggest a test or evaluation endpoint. Should this endpoint be in the public changelog?
- [ ] Q2. `GET /eval-added/status`: The spec defines no tags, parameters, or response body schema. The `200` response has only the description "The service status." What does the response body contain, and should the spec document it?

## Evidence

- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed: the path is in after.yaml (operationId `evalGetStatus`, summary "Get service status") and not in before.yaml.
