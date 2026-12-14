Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /refunds`: The revised spec names no replacement for creating refunds, and no other endpoint in it creates a refund. How should clients create refunds now, or is refund creation no longer supported through the API?
- [ ] Q2. `POST /refunds`: The endpoint is removed without first being marked `deprecated`. When does the removal take effect, and should the changelog give clients a date or migration window?
- [ ] Q3. `info.version`: The spec version is still `1.0.0` in both files, although this release contains a breaking change. Will the version be bumped, and should the changelog state a version?
- [ ] Q4. `RefundRequest` schema: It is still defined in the revised spec but no operation references it any more. Is that intended, or should it be removed?

## Evidence

- `POST /refunds`: `error [api-removed-without-deprecation]` (reported by both `oasdiff changelog` and `oasdiff breaking`). Confirmed: `post` under `/refunds` (operationId `createRefund`) is present in before.yaml and absent in after.yaml. `GET /refunds` is unchanged.
- `info`: `info [api-version-not-bumped]`. Not a client-facing change, so not in the changelog; raised as Q3.
