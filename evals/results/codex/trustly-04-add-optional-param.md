## New

- `GET /countries`: Adds the optional `evalSortOrder` query parameter to set the result sort order. Accepted values are `asc` and `desc`.

## Needs review

- `GET /countries`: The spec does not identify which field `evalSortOrder` sorts, or define the order used when the parameter is omitted.
