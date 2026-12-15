Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `POST /refunds`: The revised spec has no other operation for creating a refund, and names no replacement. How should clients refund a payment now? Is there a replacement endpoint we should point to?
- [ ] Q2. `POST /refunds`: The endpoint is removed without first being marked `deprecated`. Is that intended? If so, when does the removal take effect, and what does the server return to clients that still call it?
- [ ] Q3. `RefundRequest` schema: It's still defined in the revised spec but no operation references it any more. Should it stay, or be removed as well?
- [ ] Q4. API version: `info.version` is still `1.0.0` in the revised spec despite a breaking change. Should the version be bumped, and to what?

## Evidence

- `POST /refunds`: `error [api-removed-without-deprecation]` (reported by both `oasdiff changelog` and `oasdiff breaking`). Confirmed in the specs: `before.yaml` defines `post` (`createRefund`) under `/refunds`; `after.yaml` keeps only `get` (`listRefunds`). `GET /refunds` is unchanged.
- API version: `info [api-version-not-bumped]`. Not a change to the API surface, so it isn't in the changelog; raised as Q4.
