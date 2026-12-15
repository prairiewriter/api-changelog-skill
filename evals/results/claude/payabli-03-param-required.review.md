Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /Bill/approval/{idBill}`: In the revision, `autocreateUser` is `required: true` but its schema still declares `default: false`. A default has no effect on a required parameter. Is the parameter meant to be required, or should it stay optional with a default of `false`? If it's required, should the `default` be removed from the spec?
- [ ] Q2. `POST /Bill/approval/{idBill}`: The spec doesn't say what happens to existing requests that omit `autocreateUser`. Will the server reject them, and from what date or version does the requirement take effect?
- [ ] Q3. API version: oasdiff reports that the spec's `info.version` is still `1.0.0` despite a breaking change. Should the version be bumped for this release, and should the changelog name a version?

## Evidence

- `POST /Bill/approval/{idBill}`: `error [request-parameter-became-required]` — "the `query` request parameter `autocreateUser` became required". Confirmed in both files: `required: false` in before.yaml, `required: true` in after.yaml; description, type (`boolean`), and `default: false` unchanged.
- `info [api-version-not-bumped]` — "a breaking change was detected but the version is still `1.0.0`". Not an API change, so it's not in the changelog; raised as Q3.
