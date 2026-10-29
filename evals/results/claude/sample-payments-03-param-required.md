## Breaking changes

- `GET /payments`: The `limit` query parameter is now required. Send `limit` with every request, as an integer from 1 to 100. (oasdiff: `error [request-parameter-became-required]`)

## Needs review

- `info.version`: oasdiff reports `info [api-version-not-bumped]`: "a breaking change was detected but the version is still `1.0.0`". Both specs show `version: 1.0.0`. Confirm whether the version should be bumped for this release.
- `GET /payments`: Neither spec gives a `default` for `limit`, so the specs don't say how many payments were returned when clients left it out. Clients that relied on that behavior can't tell from the specs which `limit` value keeps their results the same. Someone who knows the service should state the previous default.
