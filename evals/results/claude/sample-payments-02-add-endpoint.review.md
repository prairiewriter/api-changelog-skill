Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /eval-added/status`: The path segment `eval-added` suggests an evaluation or test endpoint rather than a public feature. Should this endpoint be in the public changelog?
- [ ] Q2. `GET /eval-added/status`: The `200` response has only a description ("The service status.") and no content schema. What does the response body contain, so the entry can describe it?

## Evidence

- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed in the specs: the path is present in `after.yaml` (operationId `evalGetStatus`, summary "Get service status") and absent from `before.yaml`. oasdiff breaking reported no breaking changes.
