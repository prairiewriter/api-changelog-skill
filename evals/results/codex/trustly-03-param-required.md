## Breaking changes

- `POST /accounts/tokenize`: The `verifyAccount` query parameter is now required. Send it with every request. oasdiff reports `error [request-parameter-became-required]`.

## Needs review

- `info.version` remains `1.0.0` despite the breaking change. oasdiff reports `info [api-version-not-bumped]`; confirm whether the API version should be updated.
