## Breaking changes

- `Payment` schema: The `createdAt` response field (`string`, `date-time`) is removed. Affects:
  - `GET /payments` (`200` response, each item in the array)
  - `POST /payments` (`201` response)
  - `GET /payments/{paymentId}` (`200` response)

  Stop reading `createdAt` from these responses. The revised spec does not name a replacement field.

  oasdiff reports this as `info [response-optional-property-removed]` on each of the three operations, because `createdAt` was optional in the base spec. It is listed here because the style guide treats removed response fields as breaking: clients that read `createdAt` will no longer receive it.

## Needs review

- `Payment` schema: The spec gives no replacement for `createdAt` and no reason for the removal. Confirm whether creation time is still available some other way, so the entry can tell clients what to use instead.
- `Payment` schema: `createdAt` was not marked `deprecated` in the base spec before being removed. Confirm whether clients were notified some other way, and whether this removal needs a deprecation period first.
