Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /countries`: The spec gives no default for `evalSortOrder` and doesn't say which field the results are sorted by. What is the default order when the parameter is omitted, and what is the sort key?
- [ ] Q2. `GET /countries`: The parameter name starts with "eval", which may mean it's for evaluation or testing. Is `evalSortOrder` intended for public use, and should it be in the public changelog?

## Evidence

- `GET /countries`: `info [new-optional-request-parameter]` — "added the new optional `query` request parameter `evalSortOrder`". Confirmed in after.yaml (lines 317–325: `in: query`, `required: false`, `type: string`, `enum: [asc, desc]`); not present in before.yaml.
