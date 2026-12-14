Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /v2/templates/{uuid}/versions/{versionUuid}`: The spec gives no reason for the removal and names no replacement. The `Template` schema returned by `GET /v2/templates/{uuid}` still has `currentVersion` (a `TemplateVersion`) and `currentVersionUuid`, but that covers only the current version. Is there a supported way to retrieve an earlier version of a template? If `GET /v2/templates/{uuid}` is the replacement, can the changelog say so?
- [ ] Q2. `GET /v2/templates/{uuid}/versions/{versionUuid}`: The endpoint was removed without first being marked `deprecated`. When does the removal take effect, and what do clients that still call it receive? The spec doesn't say.
- [ ] Q3. `info.version`: oasdiff reports a breaking change but `info.version` is still `1.0.0` in both specs. Should the version be bumped, and should the changelog carry a version number or release date?

## Evidence

- `GET /v2/templates/{uuid}/versions/{versionUuid}`: `error [api-path-removed-without-deprecation]`. Confirmed in the specs: the path (operationId `boardingTemplates_GetTemplateVersion`) is in before.yaml and absent from after.yaml. The `TemplateVersion` schema remains in after.yaml and is still referenced by `Template.currentVersion`.
- `info`: `info [api-version-not-bumped]`. Not a client-facing change; left out of the changelog and raised as Q3.
