## Breaking changes

- `GET /customers/lookup`: The optional `errorsList` response property is removed from the `200` and `400` responses. Clients that read this property must stop expecting it. oasdiff reports `info [response-optional-property-removed]` for each response.

## Needs review

- `GET /customers/lookup`: The revised `400` response still references `CustomerLookupResponse`, which no longer defines an error-detail property. Confirm whether `400` responses provide error details another way or no longer include them.
- `CustomerLookupResponseErrorsListItems` remains defined in the revised spec but has no references. Confirm whether it is intentionally retained.
