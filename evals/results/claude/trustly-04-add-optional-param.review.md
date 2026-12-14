Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /countries`: The parameter name `evalSortOrder` starts with "eval", which could mean it's for internal evaluation or testing. Is this parameter meant for public clients, and should it be in the public changelog? If it's public, is `evalSortOrder` the final name?
- [ ] Q2. `GET /countries`: The spec describes `evalSortOrder` only as "Sort order for the results." Which field are the results sorted by (for example, country code or country name)?
- [ ] Q3. `GET /countries`: The spec gives no default for `evalSortOrder`. What order are results returned in when the parameter is omitted?

## Evidence

- `GET /countries` (`evalSortOrder`): `info [new-optional-request-parameter]`. Confirmed in both specs: absent from `before.yaml`; present in `after.yaml` at lines 317–325 as `in: query`, `required: false`, `type: string`, `enum: [asc, desc]`. `oasdiff breaking` reported: "No breaking changes to report, but the specs are different."
