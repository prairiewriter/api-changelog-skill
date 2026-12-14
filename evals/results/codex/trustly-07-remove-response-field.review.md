Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /customers/lookup`: The optional `errorsList` field is removed from the `200` and `400` response schemas, and the specs name no replacement. Is there a replacement field or guidance clients should use for error details?

## Evidence

- `GET /customers/lookup` `200` response: `info [response-optional-property-removed]`
- `GET /customers/lookup` `400` response: `info [response-optional-property-removed]`
