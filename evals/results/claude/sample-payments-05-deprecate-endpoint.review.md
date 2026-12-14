Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: The spec marks the operation `deprecated: true` but names no replacement endpoint and gives no migration path. What should clients use to list payments instead?
- [ ] Q2. `GET /payments`: The spec gives no sunset or removal date (no `Sunset` header, extension, or description text). Is there a date or version when this endpoint will be removed, and should the changelog state it?
- [ ] Q3. `GET /payments`: Does the server signal the deprecation at runtime (for example, a `Deprecation` or `Sunset` response header)? The spec doesn't say, so the changelog doesn't mention it.

## Evidence

- `GET /payments`: `info [endpoint-deprecated]`. Confirmed in the specs: `before.yaml` has no `deprecated` field on `get` under `/payments`; `after.yaml` adds `deprecated: true` (line 41). `oasdiff breaking` reported no breaking changes, and `oasdiff diff` shows this as the only difference between the files. The operation's parameters, responses, and `POST /payments` are unchanged.
