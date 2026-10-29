## Breaking changes

- `GET /transactions/{transactionId}/user/detail`: The endpoint is removed (operation `identity_get-trustly-id-user-details`, "Get user verification details"). Requests to this path will no longer be served. oasdiff reports `error [api-path-removed-without-deprecation]`: the endpoint was not marked `deprecated` in the base spec before removal.

## Needs review

- `GET /transactions/{transactionId}/user/detail`: The revised spec doesn't name a replacement for retrieving user verification details. `GET /transactions/{transactionId}/user` still exists but returns the `User` schema, not `UserVerificationDetail`, so the specs don't show it as an equivalent. Confirm what clients should migrate to, if anything.
- The schemas used only by the removed endpoint (`UserVerificationDetail`, `TransactionsTransactionIdUserDetailGetParametersExpandSchemaItems`, `Get-trustly-id-user-detailsRequestBadRequestError`) are still defined in `components/schemas` in the revised spec. Confirm whether they should be removed or whether the endpoint removal was intentional.
- oasdiff reports `info [api-version-not-bumped]`: "a breaking change was detected but the version is still `1.0.0`". Confirm whether `info.version` should be bumped for this release.
