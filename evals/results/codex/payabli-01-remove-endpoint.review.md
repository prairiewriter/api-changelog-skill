Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /v2/templates/{uuid}/versions/{versionUuid}`: Is there a replacement endpoint or migration path clients should use?
- [ ] Q2. `info`: The breaking endpoint removal is present while the API version remains `1.0.0`. Should the API version be updated for this release?

## Evidence

- `GET /v2/templates/{uuid}/versions/{versionUuid}`: `error [api-path-removed-without-deprecation]`
- API version: `info [api-version-not-bumped]`
