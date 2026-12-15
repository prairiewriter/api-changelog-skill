Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /eval-added/status`: The path segment `eval-added` and operation ID `evalGetStatus` suggest a test or evaluation endpoint. The operation also has no tags. Should this endpoint be in the public changelog?
- [ ] Q2. `GET /eval-added/status`: The `200` response has only the description "The service status." and no response schema. What does the response body contain, so the entry can describe it?

## Evidence

- `GET /eval-added/status`: `info [endpoint-added]`. Confirmed in after.yaml (line 1747); the path is absent from before.yaml. oasdiff breaking reported no breaking changes.
