Internal: don't publish. Questions and evidence for changelog-claude.md.

## Questions for Engineering

- [ ] Q1. `GET /transactions/{transactionId}/user/detail`: The revision removes this endpoint (operation `identity_get-trustly-id-user-details`, "Get user verification details") with no prior deprecation and names no replacement. Is there a replacement endpoint or field that clients should use to get verification results and attributes? If so, the changelog entry should name it.
- [ ] Q2. `GET /transactions/{transactionId}/user/detail`: When does the removal take effect, and what will requests to this path return afterwards? The spec doesn't say, so the changelog makes no claim about runtime behavior.
- [ ] Q3. `info.version`: The version is still `1.0.0` in both specs, although this release contains a breaking change. Should the version be bumped, and should the changelog carry a version number or date?
- [ ] Q4. `UserVerificationDetail` schema: This schema (and `UserVerificationDetailDetail` and `Get-trustly-id-user-detailsRequestBadRequestError`) remain in the revision's components but no path references them any more. Is that intentional, or should they be removed too? No changelog entry is needed either way, since unreferenced schemas don't affect clients.

## Evidence

- `GET /transactions/{transactionId}/user/detail`: `error [api-path-removed-without-deprecation]` (reported by both `oasdiff changelog` and `oasdiff breaking`). Confirmed: the path is at line 523 of before.yaml and absent from after.yaml.
- `info`: `info [api-version-not-bumped]` ("a breaking change was detected but the version is still `1.0.0`"). Not a client-facing API change, so it isn't in the changelog; raised as Q3.
