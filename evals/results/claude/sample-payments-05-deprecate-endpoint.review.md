Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: The spec marks the endpoint `deprecated: true` but names no replacement. What should clients use to list payments instead?
- [ ] Q2. `GET /payments`: The spec gives no sunset date and no `Sunset` or `Deprecation` response header. Is there a removal date to announce, and will the endpoint keep returning the same responses until then?

## Evidence

- `GET /payments`: `info [endpoint-deprecated]`. Confirmed in after.yaml (line 41, `deprecated: true`); not present in before.yaml. Listed under Deprecated per the style guide; oasdiff breaking reports no breaking changes.
