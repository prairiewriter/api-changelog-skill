Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `POST /refunds`: The endpoint is removed without a replacement or migration guidance in the spec. Is there a replacement clients should use?

## Evidence

- `POST /refunds`: `error [api-removed-without-deprecation]`
- API version: `info [api-version-not-bumped]`; both specs declare version `1.0.0`. This is an informational oasdiff finding and is not a separate API change entry.
