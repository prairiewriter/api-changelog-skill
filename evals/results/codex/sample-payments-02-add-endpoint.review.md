Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /eval-added/status`: The path includes `eval`, which may indicate an evaluation or internal endpoint. Should this endpoint appear in the public changelog?
- [ ] Q2. `GET /eval-added/status`: The `200` response has no content or schema specified. Is an empty response intentional, or should the spec describe a response body?

## Evidence

- `GET /eval-added/status`: `info [endpoint-added]`
