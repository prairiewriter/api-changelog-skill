## Breaking changes

- `POST /accounts/tokenize`: The `verifyAccount` query parameter is now required. Send `verifyAccount` (`true` or `false`) with every request. Requests without it may now be rejected.
  - oasdiff: `error [request-parameter-became-required]`: "the `query` request parameter `verifyAccount` became required"

## Needs review

- `POST /accounts/tokenize`: `verifyAccount` is now `required: true`, but the revised spec still sets `default: false` and the description still says "Default value is false." A default does nothing on a required parameter. Someone who knows the product should confirm whether the parameter is really meant to be required, and update the description and default to match.
- The specs don't say when this change takes effect or what error a request without `verifyAccount` returns. The operation lists a `400` response ("One of the request parameters is invalid"), but the specs don't connect it to this parameter.
- oasdiff reports `info [api-version-not-bumped]`: "a breaking change was detected but the version is still `1.0.0`". Both specs have `info.version: 1.0.0`. Decide whether the version should be bumped for this release.
