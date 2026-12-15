Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /countries`: The spec gives no default for `evalSortOrder`. What order are results returned in when it's omitted, and which field are results sorted by?
- [ ] Q2. `GET /countries`: The `eval` prefix in `evalSortOrder` doesn't match the other parameters on this endpoint and could indicate an evaluation or test parameter. Is this the final public name, and should it be in the public changelog?

## Evidence

- `GET /countries`: `info [new-optional-request-parameter]`. Confirmed in after.yaml (query parameter, `required: false`, string enum `asc`/`desc`, description "Sort order for the results."); not present in before.yaml.
