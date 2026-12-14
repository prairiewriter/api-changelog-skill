Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /v2/templates/{uuid}/versions/{versionUuid}`: The revised spec gives no reason for the removal and names no replacement. `GET /v2/templates/{uuid}` still returns the active version in `Template.currentVersion`, but no remaining endpoint takes a `versionUuid`, so non-current (older) versions appear to have no read path. Is there a replacement that clients should use to retrieve a specific or older template version? If not, should the changelog say so?
- [ ] Q2. `GET /v2/templates/{uuid}/versions/{versionUuid}`: The endpoint was removed without first being marked `deprecated` in the spec. Is there a date when it stops working (or did it already), and should the changelog give one?
- [ ] Q3. `info.version`: The spec version is `1.0.0` in both files even though this release contains a breaking change. Should the version be bumped, and should the published changelog carry a version number or date?

## Evidence

- `GET /v2/templates/{uuid}/versions/{versionUuid}`: `error [api-path-removed-without-deprecation]` (reported by both `oasdiff breaking` and `oasdiff changelog`). Confirmed in the specs: the path is at `before.yaml` line 13912 (operationId `boardingTemplates_GetTemplateVersion`, returns `TemplateVersion`) and is absent from `after.yaml`. The `TemplateVersion` schema is still present in `after.yaml` and is still returned as `currentVersion` in the `Template` schema (`after.yaml` line 42189), used by `GET /v2/templates/{uuid}`. The client action in the changelog is limited to that spec fact; it doesn't claim a replacement for non-current versions (see Q1).
- `info`: `info [api-version-not-bumped]` ("a breaking change was detected but the version is still `1.0.0`"). Left out of the changelog because it concerns the spec's version metadata, not an API change. Raised as Q3.
