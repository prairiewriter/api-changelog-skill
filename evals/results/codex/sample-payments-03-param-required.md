## Breaking changes

- `GET /payments`: The `limit` query parameter is now required (`error [request-parameter-became-required]`). Send `limit` with every request.

## Needs review

- oasdiff reports `info [api-version-not-bumped]`: the breaking change was detected while the API version remains `1.0.0`. Confirm whether the version should be updated.
