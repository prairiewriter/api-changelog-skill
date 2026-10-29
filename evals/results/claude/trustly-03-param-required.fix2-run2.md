## Breaking changes

- `POST /accounts/tokenize`: The `verifyAccount` query parameter is now required. Send `verifyAccount` (`true` or `false`) with every request. oasdiff: `error [request-parameter-became-required]`.

## Needs review

- `POST /accounts/tokenize`: In the revision, `verifyAccount` is `required: true` but still declares `default: false`, and its description still says "Default value is false." A default has no effect on a required parameter. Confirm whether the parameter is meant to be required, and update the schema and description to match.
- API version: oasdiff reports `info [api-version-not-bumped]`: "a breaking change was detected but the version is still `1.0.0`". Both specs declare `info.version: 1.0.0`. Confirm whether the version should be bumped for this release.
