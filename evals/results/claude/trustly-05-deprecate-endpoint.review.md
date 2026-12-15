Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /accounts/tokenize`: The spec marks the endpoint `deprecated: true` but names no replacement. Which endpoint or approach should clients use instead (for example, `POST /accounts/verify`)?
- [ ] Q2. `POST /accounts/tokenize`: The spec gives no sunset date and no `Sunset` or `Deprecation` header. Is there a removal date or timeline to publish?
- [ ] Q3. `POST /accounts/tokenize`: Does deprecation change anything at runtime now (for example, warning headers in responses), or is it a documentation flag only until removal?

## Evidence

- `POST /accounts/tokenize`: `info [endpoint-deprecated]`. Confirmed in the specs: `after.yaml` adds `deprecated: true` to the operation (line 241); the operation is otherwise identical to `before.yaml` (lines 196–240). `oasdiff breaking` reports no breaking changes.
