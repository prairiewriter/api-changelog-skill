## Breaking changes

- `GET /transactions/{transactionId}/user/detail`: The endpoint is removed (`error [api-path-removed-without-deprecation]`). The specs do not identify a replacement; confirm the client migration path.

## Needs review

- The revision retains API version `1.0.0` despite the breaking change (`info [api-version-not-bumped]`). Confirm whether the version should change.
