## Breaking changes

- `GET /v2/templates/{uuid}/versions/{versionUuid}`: This endpoint (operation `boardingTemplates_GetTemplateVersion`, "Get a template version") is removed. oasdiff reports `error [api-path-removed-without-deprecation]`. The base spec didn't mark it `deprecated` first. Requests to this path will no longer work. The revision spec names no replacement for fetching a specific template version.

## Needs review

- `GET /v2/templates/{uuid}/versions/{versionUuid}`: Neither spec says why the endpoint was removed or whether a replacement is planned. `GET /v2/templates/{uuid}` still returns the `Template` schema, whose `currentVersion` field holds the active `TemplateVersion`. But nothing in the revision spec lets a client fetch a non-current version by `versionUuid`. Someone who knows the product should confirm whether clients that need older versions have a migration path.
- `info.version`: oasdiff reports `info [api-version-not-bumped]`. Both specs show version `1.0.0` even though this release has a breaking change. Confirm whether the version should be bumped.
