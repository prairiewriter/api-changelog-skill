Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `POST /accounts/tokenize`: oasdiff reports a breaking change, but the API version remains `1.0.0`. Should the API version be updated for this release?

## Evidence

- `POST /accounts/tokenize`: `error [request-parameter-became-required]`
- API version: `info [api-version-not-bumped]`
