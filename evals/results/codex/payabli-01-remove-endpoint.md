## Breaking changes

- `GET /v2/templates/{uuid}/versions/{versionUuid}`: The endpoint is removed. `error [api-path-removed-without-deprecation]`.

## Needs review

- `info [api-version-not-bumped]`: oasdiff reports that a breaking change was detected while the API version remains `1.0.0`. Confirm whether the API version should be updated.
