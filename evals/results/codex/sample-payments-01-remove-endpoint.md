## Breaking changes

- `POST /refunds`: This endpoint was removed (`error [api-removed-without-deprecation]`). Clients can no longer use it; the revision does not specify a replacement.

## Needs review

- oasdiff reports `info [api-version-not-bumped]`: a breaking change was detected, but the API version remains `1.0.0`. Confirm whether the version should change.
