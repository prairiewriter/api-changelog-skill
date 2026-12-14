Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: The revision marks this operation `deprecated: true` but gives no reason and names no replacement. Is there an endpoint or approach clients should move to for listing payments?
- [ ] Q2. `GET /payments`: The spec states no sunset date and has no `Sunset` header or extension. Is there a date when this endpoint will be removed, and should the changelog announce it?

## Evidence

- `GET /payments`: `info [endpoint-deprecated]`. Confirmed in after.yaml: `deprecated: true` on the `get` operation of `/payments`; absent in before.yaml. oasdiff breaking reports no breaking changes.
