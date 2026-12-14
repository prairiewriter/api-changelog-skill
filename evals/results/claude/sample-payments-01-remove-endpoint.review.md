Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /refunds`: The revised spec gives no replacement for creating a refund, and no other endpoint in it creates refunds. How should clients refund a payment now? If there's no replacement, should the changelog say so?
- [ ] Q2. `POST /refunds`: The endpoint was removed without first being marked `deprecated`. Is the removal effective as soon as this version is released, or is there a date clients should be told about?
- [ ] Q3. API version: `info.version` is `1.0.0` in both specs despite a breaking change. Will the version be bumped for this release, and should the changelog carry a version number?
- [ ] Q4. `RefundRequest` schema: It's still defined in the revised spec under `components/schemas`, but no operation references it now. Should it be removed from the spec, or is it kept on purpose?

## Evidence

- `POST /refunds`: `error [api-removed-without-deprecation]` (reported by both `oasdiff breaking` and `oasdiff changelog`). Confirmed in the specs: `before.yaml` defines `post` (`operationId: createRefund`) under `/refunds`, with no `deprecated` flag; `after.yaml` has only `get` (`listRefunds`) under `/refunds`. `GET /refunds` is unchanged.
- Not in changelog: `info [api-version-not-bumped]` ("a breaking change was detected but the version is still `1.0.0`"). This concerns spec metadata, not client-facing API behavior; raised as Q3 instead.
