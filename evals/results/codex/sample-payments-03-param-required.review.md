Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: What rollout date or compatibility window should clients use for this newly required parameter?
- [ ] Q2. API version: The breaking change is present while `info.version` remains `1.0.0`. Should this revision bump the API version?

## Evidence

- `GET /payments`: `error [request-parameter-became-required]`. In `before.yaml`, the `limit` query parameter has `required: false`; in `after.yaml`, it has `required: true`. The revised spec constrains it to an integer from 1 to 100.
- API version: `info [api-version-not-bumped]`. Both specs declare `info.version: 1.0.0` despite the breaking change.
