# Changelog style

This guide covers the two files the skill writes: the changelog, which is published, and the review file, which isn't. Change it to match your team's changelog.

## Sections

| Section | What goes in it |
|---|---|
| Breaking changes | Anything that can break an existing client: removed endpoints, removed response fields, new required request fields or parameters, narrower types or enums in requests, changed authentication. |
| New | Added endpoints, optional parameters, optional request fields, new response fields. |
| Changed | Changes that don't break clients and aren't additions, such as relaxed validation or wider types in requests. |
| Deprecated | Endpoints, parameters, or fields newly marked `deprecated`. Include the sunset date only if the spec states one. |

When oasdiff marks a change as `error`, it's breaking. A `warning` usually belongs in Changed, but read it: a warning about a removed enum value in a response can still break clients that validate strictly. When in doubt, list it under Breaking changes, and say why in the review file.

## Entries

- Start with the endpoint in code format, then a colon: `` `POST /payments`: ``. For a schema change, name the schema and list the affected endpoints.
- Say what changed in one sentence, in present tense: "The `limit` query parameter is now required."
- For breaking changes, add what a client must do, if the specs make it clear: "Send `limit` with every request." If they don't, ask in the review file instead of guessing.
- Use the field, parameter, and schema names exactly as they appear in the spec.
- One change per bullet. Group several changes to one endpoint under that endpoint, within each section: a breaking change and a new optional parameter on the same endpoint go in two sections.

## Don't

- Don't add a version number or date unless the user gives you one.
- Don't describe why a change was made unless the spec says so.
- Don't predict how the server will behave, such as "requests may be rejected" or "the endpoint still works," unless the spec says so. Tell the client what to change ("Send `limit` with every request"), and ask about behavior in the review file. If your team wants likely consequences in the changelog, delete this rule.
- Don't put questions, oasdiff rule IDs or levels, or notes to the writer in the changelog. They go in the review file.
- Don't use "simply," "just," "easily," or marketing language.
- Don't include documentation-only edits unless asked.

## Changelog example

```markdown
## Breaking changes

- `GET /refunds`: The `status` query parameter is now required. Send `status` with every request.
- `Payment` schema: The `fee` response field is removed. Affects `GET /payments/{id}` and `GET /payments`.

## New

- `POST /payouts/batch`: New endpoint.
```

## Review file

The review file is for the writer and Engineering. It's never published. Use this format:

- A first line that says: `Internal: don't publish. Questions and evidence for <changelog file name>.`
- **Questions for Engineering**: one item per question, each starting with an empty checkbox, `- [ ]`, then a number and the endpoint or schema. The writer checks the box, `- [x]`, when the question is answered. The render script treats any item in this section without a checked box as open. If there are no questions, write "No open questions."
- **Whether to announce**: in the same list, ask about any change that looks internal, for example an endpoint or field marked `x-internal`, or a path or description that says internal, admin, test, or beta. Ask whether it belongs in the public changelog. Leave the entry in the changelog until Engineering answers.
- **Evidence**: for each changelog entry, the oasdiff level and rule ID, quoted exactly. When you classify a change differently from oasdiff, say why.

## Review file example

```markdown
Internal: don't publish. Questions and evidence for changelog-draft.md.

## Questions for Engineering

- [ ] Q1. `Payment` schema: The spec gives no reason for removing `fee`, and names no replacement. Is there one that clients should use?
- [ ] Q2. `POST /payouts/batch`: The path and description say "beta". Should this endpoint be in the public changelog?

## Evidence

- `GET /refunds`: `error [request-parameter-became-required]`
- `Payment` schema: `info [response-optional-property-removed]` on both endpoints. Listed as breaking because the style guide counts removed response fields as breaking.
- `POST /payouts/batch`: `info [endpoint-added]`
```
