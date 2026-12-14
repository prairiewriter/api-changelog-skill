Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. API version: The revision keeps the API version at `1.0.0` despite a breaking change. Is that intentional, or should the version be updated?

## Evidence

- `POST /accounts/tokenize`: `error [request-parameter-became-required]`
- API version: `info [api-version-not-bumped]`