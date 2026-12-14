Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /eval-added/status`: The path segment `eval-added` and the operation ID `evalGetStatus` suggest an evaluation or test endpoint, and the operation has no tag, so it doesn't appear in any documented API group. Should this endpoint be in the public changelog?
- [ ] Q2. `GET /eval-added/status`: The spec defines only a `200` response with the description "The service status." and no response body schema. What does the response contain, and should the spec document it?
- [ ] Q3. `GET /eval-added/status`: The operation declares no `security` requirement, and the spec has no top-level `security`. Does this endpoint require authentication, such as the Bearer token used by other endpoints?

## Evidence

- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed: the path appears in `after.yaml` (operationId `evalGetStatus`, summary "Get service status") and not in `before.yaml`. `oasdiff breaking` reported no breaking changes.
