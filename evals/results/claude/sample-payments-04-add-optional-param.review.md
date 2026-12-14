Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: The spec doesn't say which field `evalSortOrder` sorts by (for example, creation date). Which field is it, so the changelog can name it?
- [ ] Q2. `GET /payments`: The spec gives no `default` for `evalSortOrder`. What order are results returned in when the parameter is omitted, and is that the same as before this change?
- [ ] Q3. `GET /payments`: The parameter name starts with "eval", which could mean an evaluation or test feature. Is `evalSortOrder` intended for public use, and should it be in the public changelog under this name?

## Evidence

- `GET /payments`: `info [new-optional-request-parameter]` ("added the new optional `query` request parameter `evalSortOrder`"). Confirmed in after.yaml (lines 32-40: `in: query`, `required: false`, `type: string`, enum `asc`, `desc`); not present in before.yaml.
