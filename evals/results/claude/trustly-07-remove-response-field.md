## Breaking changes

- `CustomerLookupResponse` schema: The `errorsList` response field is removed. Affects the `200` and `400` responses of `GET /customers/lookup`. Stop reading `errorsList` from these responses. oasdiff reports this as `info [response-optional-property-removed]` (once for `200`, once for `400`), not as an error. It's listed here because the field was optional but documented as "Present only on error responses." A client that reads `errorsList` to get error details from a `400` response will no longer receive them.

## Needs review

- `GET /customers/lookup`: Neither spec says what replaces `errorsList`. In after.yaml, the `400` response still uses `CustomerLookupResponse`, which now has only `isInTrustlyNetwork`, so the spec defines no error-detail field for a `400`. Confirm whether error details are now returned some other way (for example, the `errors` array that the `401` response uses) or are no longer returned.
- `CustomerLookupResponseErrorsListItems` schema: Still defined in after.yaml, but nothing references it anymore. Confirm whether it should be removed or is still in use.
