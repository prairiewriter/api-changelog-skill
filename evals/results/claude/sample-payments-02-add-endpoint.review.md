Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /eval-added/status`: The path prefix `eval-added` and the operation ID `evalGetStatus` suggest this endpoint may be for evaluation or testing rather than for public use. Should it be in the public changelog?
- [ ] Q2. `GET /eval-added/status`: The `200` response has no content or schema in the spec, only the description "The service status." What does the response body contain, if anything? Should the spec define it before this is announced?

## Evidence

- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed in the specs: the path is defined in `after.yaml` (line 112, `operationId: evalGetStatus`, summary "Get service status") and doesn't appear in `before.yaml`.
- `oasdiff breaking` reported: "No breaking changes to report, but the specs are different."
