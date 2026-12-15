Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: The API version remains `1.0.0` despite this breaking change. Should the API version be updated?

## Evidence

- `GET /payments`: `error [request-parameter-became-required]`
- API version: `info [api-version-not-bumped]`
