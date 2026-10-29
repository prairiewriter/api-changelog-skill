## Breaking changes

- `POST /Bill/approval/{idBill}`: `autocreateUser` is now a required query parameter (`error [request-parameter-became-required]`). Send it with every request.

## Needs review

- oasdiff reports `info [api-version-not-bumped]`: the breaking change was detected, but the API version remains `1.0.0` in both specs. Confirm whether the version should change.
