Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /customers/lookup`: In the base spec, `errorsList` was described as "Present only on error responses." The revision removes it and names no replacement, and the `400` response still uses `CustomerLookupResponse`, which now has only `isInTrustlyNetwork`. How should clients get error details from a `400` response now? Is there a replacement field or schema the changelog should point to?
- [ ] Q2. `CustomerLookupResponseErrorsListItems` schema: This schema is still defined in the revision but nothing references it any more. Should it be removed from the spec, or is it meant to be reused somewhere?

## Evidence

- `CustomerLookupResponse` schema / `GET /customers/lookup`: `info [response-optional-property-removed]` for both the `200` and `400` responses. Confirmed in the specs: `errorsList` is present in `CustomerLookupResponse` in before.yaml and absent in after.yaml; `GET /customers/lookup` is the only operation that references the schema. Listed as breaking, though oasdiff rates it `info`, because the style guide counts removed response fields as breaking: clients that read `errorsList` on `400` responses lose that data.
- `oasdiff breaking` reported no breaking changes.
