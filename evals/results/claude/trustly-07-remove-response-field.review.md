Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /customers/lookup`: The `400` response still uses `CustomerLookupResponse`, which now has only `isInTrustlyNetwork`. In the base spec, `errorsList` was described as "Present only on error responses." How do clients get error details from a `400` response now? Is there a replacement field or schema they should read?
- [ ] Q2. `CustomerLookupResponseErrorsListItems` schema: It is still defined in the revision but no longer referenced anywhere. Is it meant to stay, or is its removal pending?

## Evidence

- `CustomerLookupResponse` schema / `GET /customers/lookup` `200` response: `info [response-optional-property-removed]` ("removed the optional property `errorsList` from the response with the `200` status").
- `CustomerLookupResponse` schema / `GET /customers/lookup` `400` response: `info [response-optional-property-removed]` ("removed the optional property `errorsList` from the response with the `400` status").
- Both listed under Breaking changes, although oasdiff rates them `info`, because the style guide counts removed response fields as breaking. Clients that parsed `errorsList` on `400` responses lose that error detail.
- Verified in the specs: `before.yaml` lines 4247–4258 define `errorsList` (array of `CustomerLookupResponseErrorsListItems`) on `CustomerLookupResponse`; in `after.yaml` lines 4247–4253 the schema has only `isInTrustlyNetwork`. Both specs reference `CustomerLookupResponse` from the `200` and `400` responses of `GET /customers/lookup` (lines 640 and 646); no other operation references it.
