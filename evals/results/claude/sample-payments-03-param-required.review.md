Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: Neither spec declares a default for `limit`. What did the server return when `limit` was omitted before this change, and what happens now to requests that omit it? Clients need this to judge the impact.
- [ ] Q2. `GET /payments`: oasdiff reports `info [api-version-not-bumped]`: this is a breaking change but `info.version` is still `1.0.0` in both specs, and the server URL is still `/v1`. Should the version be bumped, and is there an effective date or transition period to announce?

## Evidence

- `GET /payments`: `error [request-parameter-became-required]`: "the `query` request parameter `limit` became required". Confirmed in the specs: `required: false` in before.yaml, `required: true` in after.yaml; the schema (integer, `minimum: 1`, `maximum: 100`) is unchanged.
- `info`: `info [api-version-not-bumped]`: "a breaking change was detected but the version is still `1.0.0`". Not a change to the API itself, so it isn't a changelog entry; raised as Q2.
