Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /accounts/tokenize`: The spec marks this endpoint `deprecated: true` but names no replacement, and its summary and description are unchanged. Which endpoint or workflow should clients use instead to tokenize ACH or IBAN account details?
- [ ] Q2. `POST /accounts/tokenize`: The spec gives no sunset date (no `x-sunset` extension or date in the description). Is there a date after which the endpoint will be removed or stop working, and should the changelog state it?
- [ ] Q3. `POST /accounts/tokenize`: Should the operation's `description` be updated to say it is deprecated and point to the replacement, so the API reference matches the changelog?

## Evidence

- `POST /accounts/tokenize`: `info [endpoint-deprecated]`. Confirmed in after.yaml, line 241: `deprecated: true` added to the `post` operation; before.yaml has no `deprecated` key for it. A text diff of the two files shows this is the only difference. `oasdiff breaking` reported: "No breaking changes to report, but the specs are different."
