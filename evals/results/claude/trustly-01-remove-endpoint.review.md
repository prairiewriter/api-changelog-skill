Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /transactions/{transactionId}/user/detail`: The revised spec gives no replacement for the verification and attribute details this endpoint returned (`UserVerificationDetail`). Is there an endpoint clients should use instead, for example `GET /transactions/{transactionId}/user`, or is this data no longer available?
- [ ] Q2. `GET /transactions/{transactionId}/user/detail`: The endpoint was removed without first being marked `deprecated`. Is the removal already in effect, or is there a date or sunset period to announce? What happens to clients that still call it?
- [ ] Q3. API version: `info.version` is still `1.0.0` in the revised spec, although a breaking change was made. Should the version be bumped, and should the changelog carry a version number?

## Evidence

- `GET /transactions/{transactionId}/user/detail`: `error [api-path-removed-without-deprecation]`. Confirmed in the specs: the path is at line 523 of before.yaml and absent from after.yaml.
- API version: `info [api-version-not-bumped]`. Not a change to the API surface, so it isn't in the changelog; raised as Q3.
