Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /accounts/tokenize`: The spec marks the endpoint `deprecated: true` but names no replacement, and its description is unchanged. Is there an endpoint or flow clients should move to?
- [ ] Q2. `POST /accounts/tokenize`: The spec gives no sunset date and no `Sunset` or `Deprecation` header. Is there a removal date, and does the endpoint keep working as before until then?

## Evidence

- `POST /accounts/tokenize`: `info [endpoint-deprecated]`. Confirmed in the specs: `after.yaml` adds `deprecated: true` to the operation (line 241); `before.yaml` has no `deprecated` key. oasdiff breaking reports no breaking changes.
