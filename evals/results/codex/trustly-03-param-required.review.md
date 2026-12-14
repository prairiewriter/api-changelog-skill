Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `POST /accounts/tokenize`: The parameter description says the default value is `false`, but the parameter is now required. Should clients send `verifyAccount=false` when they do not want account verification? Does this parameter's required status imply a behavior change beyond requiring an explicit value?

## Evidence

- `POST /accounts/tokenize`: `error [request-parameter-became-required]`