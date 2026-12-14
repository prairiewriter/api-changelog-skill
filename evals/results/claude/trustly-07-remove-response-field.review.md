Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /customers/lookup`: The spec removes `errorsList` (described in the base spec as "Present only on error responses.") and names no replacement. The `400` response still uses `CustomerLookupResponse`, which now has only `isInTrustlyNetwork`. Where should clients get error details for a `400` response now? Is there a replacement field or schema to name in the changelog?
- [ ] Q2. `CustomerLookupResponseErrorsListItems` schema: It's still defined in the revision spec, but nothing references it anymore. Is it meant to be kept (for example, for a replacement error format), or should it be removed from the spec?
- [ ] Q3. `GET /customers/lookup`: Does this removal take effect immediately, or is there a date or version clients should plan for? The specs don't say.

## Evidence

- `CustomerLookupResponse` schema / `GET /customers/lookup`:
  - `info [response-optional-property-removed]`: "removed the optional property `errorsList` from the response with the `200` status"
  - `info [response-optional-property-removed]`: "removed the optional property `errorsList` from the response with the `400` status"
  - `oasdiff breaking` reported: "No breaking changes to report, but the specs are different."
  - Listed as breaking, not as oasdiff's `info`, because the style guide counts removed response fields as breaking: clients that read `errorsList` (in particular from `400` responses) lose that data.
  - Verified in the specs: `before.yaml` lines 4247–4258 define `errorsList` on `CustomerLookupResponse`; `after.yaml` lines 4247–4253 define only `isInTrustlyNetwork`. `CustomerLookupResponse` is referenced only by `GET /customers/lookup` (`200` and `400`) in both files.
