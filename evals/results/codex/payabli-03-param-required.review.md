Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `info` reports `api-version-not-bumped`: a breaking change was detected, but the API version remains `1.0.0`. Should the API version be updated?

## Evidence

- `POST /Bill/approval/{idBill}`: `error [request-parameter-became-required]`
- API version: `info [api-version-not-bumped]`
