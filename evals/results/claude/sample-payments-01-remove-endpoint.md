## Breaking changes

- `POST /refunds`: The endpoint (`createRefund`, "Refund a payment") is removed. It was not marked `deprecated` before removal (oasdiff: `error [api-removed-without-deprecation]`). Clients that create refunds through this endpoint will stop working. The revised spec does not name a replacement.

## Needs review

- `POST /refunds`: The revised spec offers no other way to create a refund. `GET /refunds` is still available, but only lists refunds. Someone who knows the product should confirm what clients should use instead, and whether a migration path or timeline needs to be announced.
- `RefundRequest` schema: It is still defined in the revised spec, but no operation references it now that `POST /refunds` is gone. Confirm whether it should be removed or is kept on purpose.
- `info.version`: oasdiff reports `info [api-version-not-bumped]`: "a breaking change was detected but the version is still `1.0.0`". Confirm whether the version should be bumped before release.
