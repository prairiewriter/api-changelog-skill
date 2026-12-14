Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. API version: oasdiff reports a breaking change while the spec remains at `1.0.0`. Is a version update planned?

## Evidence

- `POST /Bill/approval/{idBill}`: `error [request-parameter-became-required]`
- API version: `info [api-version-not-bumped]`
