## Breaking changes

- `POST /accounts/tokenize`: The `verifyAccount` query parameter is now required. Send `verifyAccount` (`true` or `false`) with every request. Requests without it may now be rejected. (oasdiff: `error [request-parameter-became-required]`)

## Needs review

- `POST /accounts/tokenize`: `verifyAccount` is now `required: true`, but the revision still sets `default: false` and its description still says "Default value is false." A default has no effect on a required parameter. Should the default and description be removed, or should the parameter stay optional?
- oasdiff reports `info [api-version-not-bumped]`: "a breaking change was detected but the version is still `1.0.0`". Decide whether `info.version` should be bumped for this release.
