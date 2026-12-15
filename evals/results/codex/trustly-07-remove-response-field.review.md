Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /customers/lookup`: Why was `errorsList` removed from the `200` and `400` responses, and is there a replacement clients should use?

## Evidence

- `GET /customers/lookup`: `info [response-optional-property-removed]` on the `200` response.
- `GET /customers/lookup`: `info [response-optional-property-removed]` on the `400` response.
- Listed under Breaking changes because the style guide classifies removed response fields as breaking, although oasdiff reports both changes as info.
