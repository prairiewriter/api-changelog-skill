Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /Bill/approval/{idBill}`: `autocreateUser` is now `required: true` but still declares `default: false` in its schema. A default has no effect on a required parameter. Is the parameter really required, or should it stay optional with a default of `false`? If it's required, should the `default` be removed from the spec?
- [ ] Q2. `POST /Bill/approval/{idBill}`: The spec doesn't say when this requirement takes effect or what happens to requests that omit `autocreateUser`. Is there an effective date, or a transition period clients should know about?
- [ ] Q3. Spec version: `info.version` is `1.0.0` in both files even though this release contains a breaking change. Should the version be bumped, and should the changelog carry a version number?

## Evidence

- `POST /Bill/approval/{idBill}`: `error [request-parameter-became-required]` — "the `query` request parameter `autocreateUser` became required". Confirmed in the specs: `required: false` in before.yaml (line 11498), `required: true` in after.yaml (line 11498). Schema (`type: boolean`, `default: false`) and description are unchanged.

## Not in the changelog

- `info [api-version-not-bumped]` — "a breaking change was detected but the version is still `1.0.0`". This is about the spec's metadata, not a change to the API, so it isn't a changelog entry. Raised as Q3.
