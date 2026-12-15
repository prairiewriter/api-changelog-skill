Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /eval-added/status`: The `200` response has only a description ("The service status.") and no content type or schema. What does the response body contain, so the changelog can describe it?
- [ ] Q2. `GET /eval-added/status`: The path segment "eval-added" reads like a test or evaluation route rather than a public one. Should this endpoint be in the public changelog?

## Evidence

- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed present in after.yaml (operationId `evalGetStatus`, summary "Get service status") and absent from before.yaml. oasdiff breaking reported no breaking changes.
