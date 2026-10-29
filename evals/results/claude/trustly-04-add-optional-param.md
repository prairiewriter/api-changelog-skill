## New

- `GET /countries`: New optional `evalSortOrder` query parameter sets the sort order of the results. Allowed values are `asc` and `desc`.

## Needs review

- `GET /countries`: The spec doesn't say which field `evalSortOrder` sorts by, or what order results come back in when the parameter is omitted. No default value is defined. Confirm both with the API owner before documenting them.
