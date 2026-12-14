Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: `limit` is now required. Neither spec states a default value for `limit`, so the spec doesn't say how many payments the endpoint returned before when `limit` was omitted, or what happens now to a request without it. What should clients that don't send `limit` today expect, and is there a value we should recommend to keep their current behavior?
- [ ] Q2. API version: The spec version is `1.0.0` in both files, although this release contains a breaking change (oasdiff reports `info [api-version-not-bumped]`). Will the version be bumped, and is there an effective date or version number the changelog should state?

## Evidence

- `GET /payments`: `error [request-parameter-became-required]`. Confirmed in the specs: `limit` (`in: query`) is `required: false` in before.yaml and `required: true` in after.yaml. Its schema (`type: integer`, `minimum: 1`, `maximum: 100`) is unchanged; the "1 to 100" range in the entry comes from that schema.
- `info [api-version-not-bumped]` ("a breaking change was detected but the version is still `1.0.0`"): Not included in the changelog. It describes the spec's metadata, not a change to the API. Raised as Q2.
