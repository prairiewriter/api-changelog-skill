Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /v2/templates/{uuid}/versions/{versionUuid}`: What should clients use instead, if anything, and what migration guidance should accompany this removal?

## Evidence

- `GET /v2/templates/{uuid}/versions/{versionUuid}`: `error [api-path-removed-without-deprecation]`
- API version: `info [api-version-not-bumped]`; oasdiff reports that a breaking change was detected but the version is still `1.0.0`.
