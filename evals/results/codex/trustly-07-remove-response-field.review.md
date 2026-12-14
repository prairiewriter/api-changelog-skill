Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /customers/lookup`: The spec does not say why `errorsList` was removed or whether another field replaces it. Is there a replacement clients should use?
- [ ] Q2. `GET /customers/lookup`: Should clients update handling for both `200` and `400` responses, given the property was removed from both response schemas?

## Evidence

- `GET /customers/lookup` (`200` response): `info [response-optional-property-removed]`
- `GET /customers/lookup` (`400` response): `info [response-optional-property-removed]`
- Both removals are listed under Breaking changes because the style guide classifies removed response fields as breaking, although oasdiff reports each at `info` level.
