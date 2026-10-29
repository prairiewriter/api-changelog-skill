## Breaking changes

- `POST /accounts/tokenize`: The `verifyAccount` query parameter is now required. Send `verifyAccount` (`true` or `false`) with every request. Requests that leave it out may now be rejected.

## Needs review

- `POST /accounts/tokenize`: `verifyAccount` is now `required: true`, but the revised spec still says "Default value is false" in its description and keeps `default: false` in its schema. A default has no effect on a required parameter. Confirm whether the parameter should be required, or whether the default and description should be removed.
- Both specs report `info.version` as `1.0.0`. oasdiff notes that a breaking change was detected without a version bump. Confirm the version this change ships in.
- oasdiff lists this change as a warning, not an error. It's listed under Breaking changes because the style guide treats new required request parameters as breaking: clients that omit `verifyAccount` today would fail the new validation.
