Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: The spec gives no reason for removing `createdAt` and names no replacement. Is there a replacement clients should use?
- [ ] Q2. `POST /payments`: The spec gives no reason for removing `createdAt` and names no replacement. Is there a replacement clients should use?
- [ ] Q3. `GET /payments/{paymentId}`: The spec gives no reason for removing `createdAt` and names no replacement. Is there a replacement clients should use?

## Evidence

- `GET /payments`: `info [response-optional-property-removed]`
- `POST /payments`: `info [response-optional-property-removed]`
- `GET /payments/{paymentId}`: `info [response-optional-property-removed]`
