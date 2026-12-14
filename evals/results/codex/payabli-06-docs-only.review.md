Internal: don't publish. Questions and evidence for changelog-codex.md.

## Questions for Engineering

No open questions.

## Evidence

- `POST /Bill/approval/{idBill}`: oasdiff reported `No changes to report, but the specs are different.` in `oasdiff changelog` and `No breaking changes to report, but the specs are different.` in `oasdiff breaking`. `oasdiff diff` identifies only a description change. The before and after specs confirm that only the operation description changed; omitted as documentation-only.
- No changelog entries, so there are no per-entry levels or rule IDs to record.
