Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: The spec doesn't say which field `evalSortOrder` sorts by, or what order applies when the parameter is omitted (no `default` is set). What should the changelog tell clients?
- [ ] Q2. `GET /payments`: The parameter name starts with "eval", which may mean it's for evaluation or testing rather than public use. Should `evalSortOrder` be in the public changelog, and is this the final public name?

## Evidence

- `GET /payments`: `info [new-optional-request-parameter]`. Confirmed in the specs: `evalSortOrder` (query, `required: false`, string enum `asc`/`desc`) is present in after.yaml and absent from before.yaml.
