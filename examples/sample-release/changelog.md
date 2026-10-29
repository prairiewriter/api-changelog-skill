## Breaking changes

- `GET /refunds`: The `paymentId` query parameter is now required. Send `paymentId` with every request. (oasdiff: `error [request-parameter-became-required]`)
- `Payment` schema: The `status` response field can now return `refunded`, in addition to `pending`, `settled`, and `failed`. Update clients to handle `refunded`, especially clients that validate responses against a fixed set of values. Affects `GET /payments`, `POST /payments`, and `GET /payments/{paymentId}`. (oasdiff: `error [response-property-enum-value-added]` on each of the three endpoints)
- `Refund` schema: The `reason` response field is removed. Clients that read `reason` will no longer receive it. Affects `GET /refunds` and `POST /refunds`. (oasdiff: `info [response-optional-property-removed]`. oasdiff rates this `info` because the field was optional, but the style guide counts removed response fields as breaking.)

## New

- `POST /payments/{paymentId}/capture`: New endpoint. Captures a payment and returns the `Payment`. Returns `404` if the payment isn't found.
- `POST /payments/{paymentId}/refunds`: New endpoint. Refunds the payment named in the path and returns the `Refund`. The request body is optional. It takes an optional `amount`, and the refund defaults to the full payment amount if you leave `amount` out.
- `GET /payments`:
  - New optional `createdAfter` query parameter (`date-time`). Returns only payments created after this time.
  - The `status` query parameter now accepts `refunded`.

## Deprecated

- `POST /refunds`: Deprecated. The spec says to use `POST /payments/{paymentId}/refunds` instead. The spec gives no sunset date.

## Needs review

- `Refund` schema: The specs don't say why `reason` was removed or whether something replaces it. Confirm it's intentional and whether clients that depend on it have an alternative. Confirm too whether it belongs under Breaking changes, since oasdiff rates it `info`.
- `POST /payments/{paymentId}/capture`: The description says it "Captures a payment that was authorized earlier," but no endpoint in either spec authorizes a payment, and `Payment.status` has no authorized state (`pending`, `settled`, `failed`, `refunded`). Find out which payments can be captured, what `status` a payment has before and after capture, and what the endpoint returns when the payment can't be captured. Only `200` and `404` are documented.
- `Payment` schema: oasdiff suggests marking `status` with `x-extensible-enum` if more values are expected. Check whether `status` will keep gaining values, so the changelog can tell clients to accept unknown values.
- Versioning: The spec's `info.version` goes from `1.0.0` to `1.1.0` even though this release has breaking changes. oasdiff reports `info [api-major-version-not-bumped]`. Confirm the version number before publishing.
