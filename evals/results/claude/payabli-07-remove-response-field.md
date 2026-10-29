## Breaking changes

- `GET /Bill/approval/{idBill}/{approved}`: The `responseData` field is removed from the `200` response (`SetApprovedBillResponse` schema). Stop reading `responseData` from this response. In the base spec it held the bill identifier on success, and that ID is also the `idBill` path parameter you send in the request.

## Needs review

- oasdiff reports this as `info [response-optional-property-removed]`, so `oasdiff breaking` reports no breaking changes. It's listed under Breaking changes because the style guide treats a removed response field as breaking: clients that read `responseData` stop getting a value. Confirm that's the right classification.
- In the base spec, `responseData` is typed `integer`, but its description says it contains "the reason for the error" when `isSuccess` is false. The specs don't say whether error details are now returned somewhere else, such as `responseText`.
- The specs don't say why the field was removed, or whether the API still returns it during a transition period.
- `ModifyApprovalBillResponse` still has the same `responseData` field in the revision. Check whether keeping it there is intended or whether it should have been removed too.
