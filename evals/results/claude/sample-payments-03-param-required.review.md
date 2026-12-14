Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: `limit` changed from optional to required, and the spec doesn't say why or what happens to a request that omits it. Should the changelog tell clients what response to expect without `limit`, and is there a date when this takes effect?
- [ ] Q2. API version: oasdiff reports a breaking change, but `info.version` is still `1.0.0` in both specs. Will the version be bumped before release, and should the changelog name a version?

## Evidence

- `GET /payments`: `error [request-parameter-became-required]` ("the `query` request parameter `limit` became required"). Confirmed in both specs: `required: false` in before.yaml, `required: true` in after.yaml. The schema (`integer`, `minimum: 1`, `maximum: 100`) is unchanged. This is the only line that differs between the two files.
- API version: `info [api-version-not-bumped]` ("a breaking change was detected but the version is still `1.0.0`"). Not an API change, so it isn't in the changelog; raised as Q2.
