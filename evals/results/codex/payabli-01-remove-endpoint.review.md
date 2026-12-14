Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /v2/templates/{uuid}/versions/{versionUuid}`: Is there a replacement for retrieving a specific immutable template version, and what should clients use instead?
- [ ] Q2. `GET /v2/templates/{uuid}/versions/{versionUuid}`: When does this removal take effect?
- [ ] Q3. API version: The revision retains version `1.0.0` despite the breaking change. Is the version meant to remain unchanged?

## Evidence

- `GET /v2/templates/{uuid}/versions/{versionUuid}`: `error [api-path-removed-without-deprecation]`
- API version: `info [api-version-not-bumped]`
