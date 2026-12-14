Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /accounts/tokenize`: The only difference between the specs is that this operation's description now ends with "Updated wording for the eval." That sentence reads like an internal note rather than API documentation. Is it meant to ship in the published spec?

## Evidence

- oasdiff 1.35.0 `changelog`: "No changes to report, but the specs are different." (0 error, 0 warning, 0 info)
- oasdiff 1.35.0 `breaking`: "No breaking changes to report, but the specs are different."
- `oasdiff diff` shows one structural difference: the description of `POST /accounts/tokenize` changed from "Convert legacy ACH ABA routing and account numbers or an International Bank Account Number (IBAN) into a verified token to meet NACHA requirements." to the same text followed by "Updated wording for the eval." This is a documentation-only edit, so it's left out of the changelog per the style guide.
