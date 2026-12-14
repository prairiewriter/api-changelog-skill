Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `POST /refunds`: Is there a replacement operation clients should use, or other migration guidance?

## Evidence

- `POST /refunds`: `error [api-removed-without-deprecation]`. The before spec defines this operation; the after spec retains `GET /refunds` but omits `POST /refunds`.
- API version: `info [api-version-not-bumped]`. The after spec still declares version `1.0.0` despite the detected breaking change. No changelog entry added because this is version metadata, not a client-facing API operation change.