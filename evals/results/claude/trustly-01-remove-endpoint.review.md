Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /transactions/{transactionId}/user/detail`: The revised spec names no replacement for this endpoint. Is there another way for clients to get the verification results and attributes it returned (the `UserVerificationDetail` response)? If there is, the changelog entry should name it as the migration step.
- [ ] Q2. `GET /transactions/{transactionId}/user/detail`: The endpoint was removed without first being marked `deprecated` in the base spec. When does the removal take effect, and what happens to clients that still call it? The spec doesn't say, so the changelog states neither.
- [ ] Q3. `info.version`: Both specs give the version as `1.0.0`, even though this release removes an endpoint. Should the version be bumped, and should the changelog entry carry a version number or release date?

## Evidence

- `GET /transactions/{transactionId}/user/detail`: `error [api-path-removed-without-deprecation]`. Confirmed in the specs: the path is defined at `before.yaml` line 523 (operationId `identity_get-trustly-id-user-details`) and is absent from `after.yaml`. The neighboring `GET /transactions/{transactionId}/user` is still present in both files.
- `info`: `info [api-version-not-bumped]` ("a breaking change was detected but the version is still `1.0.0`"). Left out of the changelog because it's about the spec's version metadata, not a change to the API. Raised as Q3.
