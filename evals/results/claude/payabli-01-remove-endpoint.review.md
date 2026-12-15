Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /v2/templates/{uuid}/versions/{versionUuid}`: The spec gives no reason for the removal and names no replacement. `GET /v2/templates/{uuid}` still returns the `Template` schema, which includes `currentVersionUuid` and `currentVersion`, but that covers only the active version. How should clients retrieve a specific (non-current) template version now, if at all? Should the changelog point clients to `GET /v2/templates/{uuid}` for the current version?
- [ ] Q2. `GET /v2/templates/{uuid}/versions/{versionUuid}`: The endpoint was removed without a prior deprecation. When does the removal take effect, and is there a grace period during which existing calls still work?
- [ ] Q3. API version: The spec's `info.version` stays at `1.0.0` despite this breaking change. Should the version be bumped, and should the changelog entry carry a version number or date?

## Evidence

- `GET /v2/templates/{uuid}/versions/{versionUuid}`: `error [api-path-removed-without-deprecation]` in both `oasdiff changelog` and `oasdiff breaking`. Confirmed: the path (operationId `boardingTemplates_GetTemplateVersion`) is at line 13912 of before.yaml and absent from after.yaml. The `TemplateVersion` and `TemplateVersionServices` schemas remain in after.yaml, still referenced by `Template.currentVersion`.
- API version: `info [api-version-not-bumped]` ("a breaking change was detected but the version is still `1.0.0`"). Not a client-facing change, so it's left out of the changelog and raised as Q3.
