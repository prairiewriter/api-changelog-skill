Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /accounts/tokenize`: In after.yaml, `verifyAccount` is now `required: true`, but it still has `default: false` and its description still says "Default value is false." A default has no effect on a required parameter. Is the parameter meant to be required, or should it stay optional? If required, should the default and the description sentence be removed?
- [ ] Q2. `POST /accounts/tokenize`: What happens to a request that omits `verifyAccount` after this change (for example, a `400` response)? The spec doesn't say, so the changelog only tells clients to send it.
- [ ] Q3. API version: `info.version` is `1.0.0` in both files, although this change is breaking. Will the version be bumped, and is there a release date or effective date to publish with this entry?

## Evidence

- `POST /accounts/tokenize`: `error [request-parameter-became-required]`: "the `query` request parameter `verifyAccount` became required". Confirmed in the specs: `required: false` in before.yaml, `required: true` in after.yaml (line 207 in both files).
- Not in the changelog: `info [api-version-not-bumped]`: "a breaking change was detected but the version is still `1.0.0`". This is about spec metadata, not an API change, so it's raised as Q3 instead.
