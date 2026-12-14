Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /payments`: The spec gives no `default` for `evalSortOrder` and doesn't say which field the results are sorted by. What is the order when the parameter is omitted, and what field does `asc`/`desc` apply to? Should the changelog say so?
- [ ] Q2. `GET /payments`: The `eval` prefix in `evalSortOrder` is unusual next to `limit`. Is this parameter meant for public use, or is it for evaluation/testing and should stay out of the public changelog? If it's public, is `evalSortOrder` the final name?

## Evidence

- `GET /payments` (`evalSortOrder`): `info [new-optional-request-parameter]`. Confirmed in `after.yaml` (query, `required: false`, `type: string`, `enum: [asc, desc]`); not present in `before.yaml`. `oasdiff breaking` reported no breaking changes.
