Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /eval-added/status`: The path segment `eval-added` doesn't match the naming of any other path in the spec, and the operation has no tags or description. Is this a public endpoint that belongs in the public changelog, or an internal or test endpoint?
- [ ] Q2. `GET /eval-added/status`: The operation declares no `security` requirement, and the spec has no top-level `security`. The other operations in the spec declare `security` at the operation level. Does this endpoint require authentication? If so, which scheme?
- [ ] Q3. `GET /eval-added/status`: The `200` response has only the description "The service status." and no response schema. What does the response body contain? Should the spec define it before this is published?

## Evidence

- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed: the path is present in `after.yaml` (operationId `evalGetStatus`, summary "Get service status") and absent from `before.yaml`.
- `oasdiff breaking` output: "No breaking changes to report, but the specs are different."
- `oasdiff changelog` output: "1 changes: 0 error, 0 warning, 1 info".
