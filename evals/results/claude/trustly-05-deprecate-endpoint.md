## Deprecated

- `POST /accounts/tokenize`: This endpoint is now deprecated. It still works, and its parameters, request body, and responses are unchanged. The spec gives no sunset date.

## Needs review

- `POST /accounts/tokenize`: The spec doesn't say what replaces this endpoint, why it's deprecated, or when it will be removed. Before publishing, confirm whether there's a replacement and a removal timeline, so clients know how to migrate. oasdiff reports this as `info [endpoint-deprecated]`.
