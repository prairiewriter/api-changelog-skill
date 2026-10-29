## New

- `GET /Bill/approval/{idBill}/{approved}`: New optional `evalSortOrder` query parameter. Accepted values: `asc`, `desc`.

## Needs review

- `GET /Bill/approval/{idBill}/{approved}`: The spec describes `evalSortOrder` as "Sort order for the results," but this endpoint returns a single `SetApprovedBillResponse` object (`isSuccess`, `responseText`, `responseData`), not a list. The spec doesn't say what the parameter sorts or how it affects this response. Confirm what it does with someone who knows the product.
- `GET /Bill/approval/{idBill}/{approved}`: The spec doesn't give a default for `evalSortOrder`. Confirm what happens when it's left out.
