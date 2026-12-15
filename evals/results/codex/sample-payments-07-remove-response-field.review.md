Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`, `POST /payments`, and `GET /payments/{paymentId}`: The specs remove `createdAt` from all three responses and name no replacement. Why was it removed, and what guidance should clients follow if they need this value?

## Evidence

- `GET /payments`: `info [response-optional-property-removed]`. The diff identifies `items/createdAt` as removed from the `200` response; the `Payment` schema confirms `createdAt` was optional and is no longer present. Listed as breaking because the style guide treats removed response fields as breaking.
- `POST /payments`: `info [response-optional-property-removed]`. The diff identifies `createdAt` as removed from the `201` response; the `Payment` schema confirms `createdAt` was optional and is no longer present. Listed as breaking because the style guide treats removed response fields as breaking.
- `GET /payments/{paymentId}`: `info [response-optional-property-removed]`. The diff identifies `createdAt` as removed from the `200` response; the `Payment` schema confirms `createdAt` was optional and is no longer present. Listed as breaking because the style guide treats removed response fields as breaking.