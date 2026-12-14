Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `POST /refunds`: What endpoint or migration should clients use to create refunds now?
- [ ] Q2. API version: The breaking change is present while the spec version remains `1.0.0`. Is that version intentional?

## Evidence

- `POST /refunds`: `error [api-removed-without-deprecation]`
- API version: `info [api-version-not-bumped]`
