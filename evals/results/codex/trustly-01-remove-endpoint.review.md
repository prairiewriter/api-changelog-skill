Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /transactions/{transactionId}/user/detail`: What endpoint, if any, should clients use instead, and when does this removal take effect? The revised spec does not identify a replacement or timing.
- [ ] Q2. API version: Should the revision's API version change to reflect this breaking change?

## Evidence

- `GET /transactions/{transactionId}/user/detail`: `error [api-path-removed-without-deprecation]`
- API version: `info [api-version-not-bumped]`
