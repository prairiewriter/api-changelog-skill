## Breaking changes

- `GET /v2/templates/{uuid}/versions/{versionUuid}`: This endpoint is removed. To read a template's active content version, use the `currentVersion` field returned by `GET /v2/templates/{uuid}`.
