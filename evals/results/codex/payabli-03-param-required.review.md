Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `POST /Bill/approval/{idBill}`: The revision marks `autocreateUser` as required while retaining its `default: false`. Should clients explicitly send `false` when they do not want automatic user creation?
- [ ] Q2. API version: `oasdiff` reports a breaking change while the API version remains `1.0.0`. Is that version intentional for this revision, or should the release be associated with a different version?

## Evidence

- `POST /Bill/approval/{idBill}`: `error [request-parameter-became-required]`
- API version: `info [api-version-not-bumped]`
