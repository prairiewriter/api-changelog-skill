## Breaking changes

- `POST /Bill/approval/{idBill}`: The `autocreateUser` query parameter is now required. Send `autocreateUser` (a boolean) with every request. To keep the current behavior, send `autocreateUser=false`, the documented default.

## Needs review

- `POST /Bill/approval/{idBill}`: The revised spec marks `autocreateUser` as `required: true` but still gives it `default: false`. A default on a required parameter has no effect. Check whether the server actually rejects requests without `autocreateUser`, or whether it still falls back to `false` and the `required` flag is a mistake.
- oasdiff also reports `info [api-version-not-bumped]`: "a breaking change was detected but the version is still `1.0.0`". Decide whether `info.version` should change for this release.
