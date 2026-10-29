## New

- `GET /payments`: New optional `evalSortOrder` query parameter sets the sort order for the results. Accepted values: `asc`, `desc`.

## Needs review

- `GET /payments`: The spec doesn't say which field `evalSortOrder` sorts by, and it doesn't give a default. It also doesn't say what order results come back in when the parameter is omitted. Confirm these with someone who knows the product before publishing.
