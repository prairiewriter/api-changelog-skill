## Breaking changes

- `POST /accounts/tokenize`: The `verifyAccount` query parameter is now required. Send `verifyAccount` (`true` or `false`) with every request. Requests that leave it out, relying on the old default of `false`, may now be rejected. (oasdiff: `error [request-parameter-became-required]`)

## Needs review

- `POST /accounts/tokenize`: In `after.yaml`, `verifyAccount` is marked `required: true` but still has `default: false`, and its description still says "Default value is false." A default has no effect on a required parameter. Check whether the parameter should be required, or whether the default and description should be removed.
- oasdiff reports `info [api-version-not-bumped]`: "a breaking change was detected but the version is still `1.0.0`". Check whether `info.version` should be bumped for this release.
