Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /transactions/{transactionId}/user/detail`: Is there a replacement endpoint or migration guidance for clients using this endpoint, and when does its removal take effect?

## Evidence

- `GET /transactions/{transactionId}/user/detail`: `error [api-path-removed-without-deprecation]`
