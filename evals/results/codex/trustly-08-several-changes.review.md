Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

- [ ] Q1. `GET /transactions/{transactionId}/user/detail`: What endpoint, if any, replaces this removed endpoint, and what should existing clients use?
- [ ] Q2. `POST /accounts/verify`: Is there a recommended replacement for this deprecated endpoint?
- [ ] Q3. `GET /customers/lookup`: What should clients use in place of the removed `errorsList` property for `200` and `400` responses, if anything?
- [ ] Q4. `GET /eval-added/status`: The path contains `eval`. Is this endpoint intended for public use and should it be announced?
- [ ] Q5. API version: The revision still declares `1.0.0` despite breaking changes. Is that version intentional?

## Evidence

- `POST /accounts/tokenize`: `error [request-parameter-became-required]`
- `GET /transactions/{transactionId}/user/detail`: `error [api-path-removed-without-deprecation]`
- API version: `info [api-version-not-bumped]`
- `POST /accounts/verify`: `info [endpoint-deprecated]`
- `GET /countries`: `info [new-optional-request-parameter]`
- `GET /customers/lookup`: `info [response-optional-property-removed]` for the `200` response and `info [response-optional-property-removed]` for the `400` response. Listed under Breaking changes because the style guide treats removed response fields as breaking.
- `GET /eval-added/status`: `info [endpoint-added]`
