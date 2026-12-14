Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: The breaking change is present while the API version remains `1.0.0`. Is a version update planned?

## Evidence

- `GET /payments`: `error [request-parameter-became-required]`
- API version: `info [api-version-not-bumped]`
