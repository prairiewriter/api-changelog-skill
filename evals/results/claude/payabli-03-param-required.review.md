Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /Bill/approval/{idBill}`: `autocreateUser` is now `required: true` but still declares `default: false`. A default has no effect on a required parameter. Is the parameter meant to be required, or should it stay optional with a default of `false`? If it's required, should the `default` be removed?
- [ ] Q2. `POST /Bill/approval/{idBill}`: The spec doesn't say how the server handles a request that omits `autocreateUser`. Will existing clients that don't send it get an error, and from what date or release does this apply?
- [ ] Q3. `info.version`: The spec version is still `1.0.0` although this change is breaking. Should the version be bumped, and should the changelog name a version?

## Evidence

- `POST /Bill/approval/{idBill}`: `error [request-parameter-became-required]` ("the `query` request parameter `autocreateUser` became required"). Confirmed in both specs: `required: false` in before.yaml, `required: true` in after.yaml; type `boolean` and `default: false` unchanged.
- `info`: `info [api-version-not-bumped]` ("a breaking change was detected but the version is still `1.0.0`"). Not a change to the API surface, so not in the changelog; raised as Q3.
