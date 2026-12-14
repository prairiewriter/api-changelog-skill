Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /transactions/{transactionId}/user/detail`: What endpoint or migration path, if any, should clients use to retrieve these verification details after this removal?
- [ ] Q2. API version: The breaking change is present while the spec version remains `1.0.0`. Is that intentional, or should the version change?

## Evidence

- `GET /transactions/{transactionId}/user/detail`: `error [api-path-removed-without-deprecation]`
- API version: `info [api-version-not-bumped]`
