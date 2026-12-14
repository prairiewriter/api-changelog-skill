Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /accounts/tokenize`: `verifyAccount` is now `required: true`, but the spec still gives it `default: false` and its description still says "Default value is false." A default has no effect on a required parameter. Is the parameter meant to be required? If so, should the default and the description be removed or reworded?
- [ ] Q2. `POST /accounts/tokenize`: What happens to existing requests that omit `verifyAccount`? Previously, omitting it meant `false`. Should the changelog tell clients to send `verifyAccount=false` to keep the old behavior, and is there an effective date or transition period?
- [ ] Q3. API version: oasdiff reports that the spec version is still `1.0.0` despite a breaking change. Will the version be bumped for this release, and should the changelog name a version?

## Evidence

- `POST /accounts/tokenize`: `error [request-parameter-became-required]`. Confirmed in the specs: `verifyAccount` (in: query) changed from `required: false` (before.yaml line 207) to `required: true` (after.yaml line 207). Schema, `default: false`, and description are unchanged.
- API version: `info [api-version-not-bumped]`. Not a client-facing change, so it's left out of the changelog and raised as Q3.
