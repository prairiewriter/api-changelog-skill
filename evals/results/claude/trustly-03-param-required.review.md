Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /accounts/tokenize`: `verifyAccount` is now `required: true`, but the revised spec still declares `default: false` and the description still says "Default value is false." A default has no effect on a required parameter. Is the parameter meant to be required, or is `required: true` a mistake? If it is required, should the default and the description sentence be removed?
- [ ] Q2. `POST /accounts/tokenize`: What happens to existing requests that omit `verifyAccount`? Are they rejected (for example with the documented `400`), or does the server still apply `false`? The spec doesn't say, and clients need to know whether they must change their integration.
- [ ] Q3. `POST /accounts/tokenize`: When does this change take effect? The spec gives no date.
- [ ] Q4. API version: oasdiff reports `info [api-version-not-bumped]`: "a breaking change was detected but the version is still `1.0.0`". Should `info.version` be bumped for this release, and should the changelog name a version?

## Evidence

- `POST /accounts/tokenize`: `error [request-parameter-became-required]`: "the `query` request parameter `verifyAccount` became required". Confirmed in the specs: `required: false` in before.yaml and `required: true` in after.yaml (line 207). Schema in both is `type: boolean`, `default: false`.
- API version: `info [api-version-not-bumped]`. This is metadata, not an API change, so it isn't in the changelog. See Q4.
