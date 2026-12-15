# Sample changelog

This folder contains a changelog that the api-changelog skill drafted for one release of an invented API, the Sample Payments API. The changelog is the skill's output, unedited.

The tested version of the skill wrote this sample. In that version, the questions for Engineering are in the changelog's Needs review section, and the entries quote oasdiff. The current version writes them to a separate review file instead, so the render script won't render this sample except as a draft. This page describes the release, shows how the changelog was generated, and lists what a review of the draft found.

The folder contains these files:

| File | What it is |
|---|---|
| [`changelog.md`](changelog.md) | The draft changelog that the skill wrote. |
| [`before.yaml`](before.yaml) | The spec at version 1.0.0, the base. |
| [`after.yaml`](after.yaml) | The spec at version 1.1.0, the revision. |

## The release

Version 1.1.0 makes these changes to the spec:

- Adds the `POST /payments/{paymentId}/capture` endpoint.
- Adds the `POST /payments/{paymentId}/refunds` endpoint, and deprecates `POST /refunds` in its favor.
- Adds the optional `createdAfter` query parameter to `GET /payments`.
- Makes the `paymentId` query parameter required on `GET /refunds`.
- Adds the `refunded` value to the payment `status` field, in responses and in the `status` query parameter.
- Removes the optional `reason` field from the `Refund` schema.
- Rewords the description of the `amount` field in `PaymentRequest`. This is a documentation-only change.

The oasdiff tool, version 1.35.0, reports 12 changes for this release: 4 errors and 8 info.

## How the changelog was generated

Claude Code generated the changelog with this command, run from the root of the repository with the skill installed:

```sh
claude -p "Use the api-changelog skill. Write a changelog comparing examples/sample-release/before.yaml (base) to examples/sample-release/after.yaml (revision). Save it as examples/sample-release/changelog.md." --allowedTools "Bash(oasdiff *)" "Read" "Grep" "Glob" "Write"
```

The run was a single run, on October 29, 2026. Another run can word the changelog differently.

## Review of the draft

The draft was reviewed against the oasdiff output and both versions of the spec, following the steps in [Check the draft](../../docs/workflow.md#check-the-draft). The review found the following.

### What the draft got right

The draft is accurate and complete:

- **Coverage**: every change that oasdiff reports appears in the draft. The draft groups related changes. For example, the three oasdiff errors for the new `refunded` value are one entry, because they all come from the `Payment` schema. The documentation-only change is left out, as the style guide asks.
- **Accuracy**: each entry matches the spec. The draft doesn't invent a sunset date or a reason for a change. The one statement that goes beyond the spec, that clients that read `reason` will no longer receive it, follows directly from the removal.
- **Judgment**: oasdiff rates the removed `reason` field as `info`, because the field was optional. The draft lists it under Breaking changes, explains why, and asks Engineering to confirm the classification.
- **Client actions**: each breaking change says what clients need to do, such as sending `paymentId` with every request, or handling the new `refunded` value.
- **Replacement**: the deprecation entry names the replacement endpoint, because the spec names it.

The Needs review section also found a problem in the spec that wasn't planned. The new capture endpoint's description refers to a payment that was "authorized earlier," but the API has no way to authorize a payment, and `status` has no authorized value. The skill asks which payments can be captured and what the endpoint returns when it can't capture a payment. That's the kind of gap that's cheaper to fix before a release.

### What to change before publishing

Before the changelog is published, the writer makes these changes:

1. Review the Needs review questions with the engineers who own the spec, update the entries with their answers, and then delete the Needs review section.
2. Settle the version number. The release has breaking changes, but the version goes from 1.0.0 to 1.1.0, which oasdiff flags.
3. Decide whether to keep the oasdiff rule IDs, such as `error [request-parameter-became-required]`. They help the review, but developers who read the changelog don't need them.
4. Add the version and the release date. The skill doesn't add them, because it can't know them.
