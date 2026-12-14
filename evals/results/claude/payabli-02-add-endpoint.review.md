Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /eval-added/status`: The path segment `eval-added` and operation ID `evalGetStatus` suggest a test or evaluation endpoint. Should this endpoint be in the public changelog?
- [ ] Q2. `GET /eval-added/status`: The operation has no `security` requirement, and the spec has no top-level `security`, while the other operations in `after.yaml` declare `security` individually. Is this endpoint meant to be unauthenticated, or is the security requirement missing from the spec?
- [ ] Q3. `GET /eval-added/status`: The operation has no `tags`, no `description`, and its `200` response has no content schema. What does the response body contain, and which docs section should the endpoint appear under?

## Evidence

- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed: present in `after.yaml` (line 20694, `operationId: evalGetStatus`, summary "Get service status", one `200` response "The service status."); absent from `before.yaml`.
- `oasdiff breaking` output: "No breaking changes to report, but the specs are different."
