# Changelog style

## Sections

| Section | What goes in it |
|---|---|
| Breaking changes | Anything that can break an existing client: removed endpoints, removed response fields, new required request fields or parameters, narrower types or enums in requests, changed authentication. |
| New | Added endpoints, optional parameters, optional request fields, new response fields. |
| Changed | Changes that don't break clients and aren't additions, such as relaxed validation or wider types in requests. |
| Deprecated | Endpoints, parameters, or fields newly marked `deprecated`. Include the sunset date only if the spec states one. |
| Needs review | Changes you couldn't confirm, or that need someone who knows the product. |

When oasdiff marks a change as `error`, it's breaking. A `warning` usually belongs in Changed, but read it: a warning about a removed enum value in a response can still break clients that validate strictly. When in doubt, list it under Breaking changes and explain why.

## Entries

- Start with the endpoint in code format: `` `POST /payments` ``. For a schema change, name the schema and list the affected endpoints.
- Say what changed in one sentence, in present tense: "The `limit` query parameter is now required."
- For breaking changes, add what a client must do, if the specs make it clear: "Send `limit` with every request." If they don't, put the question under Needs review instead of guessing.
- Use the field, parameter, and schema names exactly as they appear in the spec.
- One change per bullet. Group several changes to one endpoint under that endpoint.

## Don't

- Don't add a version number or date unless the user gives you one.
- Don't describe why a change was made unless the spec says so.
- Don't use "simply," "just," "easily," or marketing language.
- Don't include documentation-only edits unless asked.

## Example

```markdown
## Breaking changes

- `GET /refunds`: The `status` query parameter is now required. Send `status` with every request.
- `Payment` schema: The `fee` response field is removed. Affects `GET /payments/{id}` and `GET /payments`.

## New

- `POST /payouts/batch`: New endpoint.

## Needs review

- `Payment` schema: oasdiff reports a type change on `amount`, but both specs show `number`. Check the source files.
```
