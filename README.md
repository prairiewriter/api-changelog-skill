# api-changelog-skill

An [Agent Skill](https://agentskills.io) that drafts an API changelog by comparing two versions of your OpenAPI specification (spec): the version from your last release and the version for your next one. The skill flags breaking changes, including some that the diff tool rates as minor, and ends with the questions that Engineering needs to answer before you publish.

## The problem

Developers build their code against your API. When the API changes, the changelog is how they find out what they need to update. If a breaking change ships without a clear entry, their integrations fail. For a payments API, that means failed transactions, support tickets, and lost trust.

Writing the changelog is slow, detailed work, and the most costly mistakes are the easiest to make: a breaking change described as minor, a removed field that nobody mentioned, or a parameter that quietly became required.

## What the skill does

An Agent Skill is a folder of instructions that an AI coding agent, such as Claude Code or Codex CLI, loads when a task calls for it. This skill teaches the agent to write an API changelog. When you give the agent the old and new versions of your spec, the skill has it do the following:

1. Run [oasdiff](https://github.com/oasdiff/oasdiff), an open source tool that compares OpenAPI specs, to find every change.
2. Check each change against both versions of the spec.
3. Write a changelog for developers, with breaking changes first, and for each breaking change, what a client has to do.
4. End with a Needs review section: everything it couldn't confirm from the spec, written as questions for the engineers who own the API.

The skill drafts. People decide what gets published.

## Why not use oasdiff alone?

The skill relies on oasdiff to find the changes. The oasdiff tool can write a changelog itself, and it has a GitHub Action that checks for breaking changes. The skill adds what a diff tool can't do:

- **Judgment about what breaks clients**: oasdiff rates some changes as `info` even though they break any client that depends on them.
- **Entries that a developer can act on**: the entries are grouped the way your changelog is, in your team's style.
- **Questions instead of guesses**: when the spec doesn't say something that a developer needs, the skill asks.
- **Less noise**: the skill leaves out documentation-only edits.

The following example comes from one of the test cases, where an optional `createdAt` field was removed from the `Payment` schema. Here's what oasdiff reports, with file paths removed:

```text
3 changes: 0 error, 0 warning, 3 info
info  [response-optional-property-removed]
      in API GET /payments
        removed the optional property `items/createdAt` from the response with the `200` status
info  [response-optional-property-removed]
      in API POST /payments
        removed the optional property `createdAt` from the response with the `201` status
info  [response-optional-property-removed]
      in API GET /payments/{paymentId}
        removed the optional property `createdAt` from the response with the `200` status
```

The output has no errors and no warnings, so an `oasdiff breaking` check in continuous integration (CI) passes. But any client that reads `createdAt` breaks. Here's the draft that Claude Code wrote with the skill:

```markdown
## Breaking changes

- `Payment` schema: The `createdAt` response field (`string`, `date-time`) is removed. Affects:
  - `GET /payments` (`200` response, each item in the array)
  - `POST /payments` (`201` response)
  - `GET /payments/{paymentId}` (`200` response)

  Stop reading `createdAt` from these responses. The revised spec does not name a replacement field.

  oasdiff reports this as `info [response-optional-property-removed]` on each of the three
  operations, because `createdAt` was optional in the base spec. It is listed here because the
  style guide treats removed response fields as breaking: clients that read `createdAt` will no
  longer receive it.

## Needs review

- `Payment` schema: The spec gives no replacement for `createdAt` and no reason for the removal.
  Confirm whether creation time is still available some other way, so the entry can tell clients
  what to use instead.
- `Payment` schema: `createdAt` was not marked `deprecated` in the base spec before being removed.
  Confirm whether clients were notified some other way, and whether this removal needs a
  deprecation period first.
```

## Sample changelog

The example in the previous section covers one change. To see a complete changelog that the skill wrote for a release with several changes, see the [sample changelog](examples/sample-release/README.md). The release adds two endpoints, deprecates one, makes a parameter required, adds an enum value to a response, and removes a response field. The sample includes both versions of the spec and the results of checking the draft against them.

## Where the skill fits

The following sections describe how the skill fits into release work.

### Release notes

The changelog is the API section of your release notes. It covers what's in the spec: endpoints, parameters, fields, and authentication. It doesn't cover new features, bug fixes, UI changes, or behavior changes that never made it into the spec. Those still come from the rest of the release.

### Release workflow

In a release, the skill and the people involved work in this order:

1. The skill drafts the changelog from the released spec and the new one.
2. The writer checks the draft against both versions of the spec: the right changes, in the right sections, with nothing invented.
3. The writer reviews the Needs review questions with the engineers who own the spec. That list is the meeting agenda.
4. The writer makes all the changes at once and publishes the changelog.

The draft must not be published until both the technical writer and an engineer who owns the spec have reviewed it. If your docs are in a Git repository, the review can happen in a pull request, and merging the pull request publishes the changelog.

For details about each step and the review requirements, see [Use the skill in a release](docs/workflow.md).

### Spec quality

The Needs review questions often point to gaps in the spec itself. In the test cases, they flagged a new endpoint with no security defined, and a required parameter that still declared a default value. Gaps like these are cheaper to fix before a release.

## When the skill isn't a fit

The skill isn't a good fit in these cases:

- **No OpenAPI spec**: the skill needs one.
- **A spec that doesn't match the API**: the skill describes what the spec says, so an out-of-date spec gives you an accurate changelog of the wrong API.
- **Changes that don't reach the spec**: if most of your changes are behavior changes behind the same endpoints, the spec doesn't show them.

## Get started

Setup consists of installing one command-line tool and copying one folder. The real work is making the style guide match your team's changelog.

To start using the skill, do the following:

1. Install oasdiff version 1.15.0 or later. On macOS, run `brew install oasdiff`. For Linux and Windows, see [Install oasdiff](docs/workflow.md#install-oasdiff).
2. Copy the `skills/api-changelog/` folder into your project: to `.claude/skills/api-changelog/` for Claude Code, or to `.agents/skills/api-changelog/` for Codex CLI.
3. In the folder that you copied, edit `references/changelog-style.md` to match your changelog: the sections, how entries are worded, and what counts as breaking.
4. Ask the agent for a changelog, and name the two versions of your spec:

   ```text
   Use the api-changelog skill. Write a changelog comparing openapi-base.yaml (base) to openapi.yaml (revision). Save it as changelog-draft.md.
   ```

5. Review the draft with the engineers who own the spec before you publish it. For what each reviewer checks, see [Review requirements](docs/workflow.md#review-requirements).

For the full workflow, including installation on macOS, Linux, and Windows, getting the base spec from Git, and reviewing the draft with Engineering, see [Use the skill in a release](docs/workflow.md).

## How the skill was tested

The tests ran the skill in two agents, Claude Code and Codex CLI. To show that the skill isn't tied to one API, the tests used the specs of three different APIs: a small invented API, and the public APIs of Trustly North America and Payabli. In use, you run the skill on one spec at a time. A script made the same seven changes to each spec, one change for each test case, and wrote an answer key for each case:

| Change | What it tests |
|---|---|
| Endpoint removed | Listed as breaking. |
| Endpoint added | Listed as new, not breaking. |
| Optional query parameter made required | Listed as breaking, with what clients need to send. |
| Optional query parameter added | Listed as new, not breaking. |
| Endpoint deprecated | Listed as deprecated, with no invented sunset date or replacement. |
| Documentation-only change | Nothing listed. |
| Optional response field removed | The judgment call: oasdiff rates it `info`, but clients that read the field break. |

That's 21 cases for each agent. The tests checked each changelog in three ways:

1. **Automatic checks**: is the change in the right section?
2. **Grading by a different agent**: no agent graded its own work. The grader checks every claim against a line in the spec.
3. **Checking the graders' verdicts against the spec**: graders make mistakes too.

### Results

The tests found the following. For all the results, see the [eval report](evals/REPORT.md).

- **All 42 changelogs passed the automatic checks**: the skill ran unchanged in both agents.
- **The tests caught a bug that reading the output wouldn't have**: Claude Code reported an oasdiff error as "a warning" in three runs out of three. The cause wasn't a hallucination. The oasdiff Markdown output marks errors with a `:warning:` icon and doesn't print the level. The skill now uses the oasdiff text output and quotes the level and rule ID exactly. In three more runs, the level was right.
- **AI graders helped, but they can't have the final say**: one grader passed every case that it graded. Another made at least three mistakes that the spec disproves, and gave the same changelog different verdicts in two runs. That's why a writer and Engineering review every draft.

## Limitations

The skill and its tests have these limitations:

- **Invented releases**: each test case makes one change, and the sample changelog uses an invented spec. The tests don't show how the skill handles a real release, or how much time it saves.
- **No automation**: the skill doesn't run on its own. Running it in CI when a pull request changes the spec would let the writer and engineers review a draft before the release. Running an agent in CI needs an API key, and each run costs money.
- **Tests on Windows only**: the scripts that set up the tests and run the agents are written in PowerShell for Windows. The Python scripts run on any system. The skill itself works on any system.

## Run the tests

You need to run the tests only if you change the skill and want to measure the effect. For instructions, see the [evals README](evals/README.md).

To test with other specs, change the following:

- **Spec sources**: the URLs in `scripts/setup.ps1`.
- **Case rules**: `scripts/make_cases.py` picks what to change with fixed rules, for example the first optional query parameter that it finds. A spec that doesn't fit a rule skips that case. To confirm that oasdiff sees every change, run `scripts/check_cases.py`.

## Repository contents

The repository contains the following files and folders:

| Path | What it is |
|---|---|
| `skills/api-changelog/` | The skill: `SKILL.md` and the changelog style guide. |
| `docs/workflow.md` | How to use the skill in a release, on macOS, Linux, or Windows. |
| `examples/sample-release/` | A sample changelog that the skill wrote, with both versions of the spec. |
| `evals/` | The tests: how to run them, the grader prompt, the results, and the report. |
| `scripts/setup.ps1` | Test setup on Windows: downloads oasdiff and the public specs, and builds the cases. |
| `scripts/make_cases.py` | Builds test cases by making one controlled change to a spec. |
| `scripts/check_cases.py` | Confirms that oasdiff sees each case's change, so the answer keys are right. |
| `scripts/run-evals.ps1` | Runs the cases in Claude Code or Codex CLI. |
| `scripts/grade.ps1` | Has a second agent grade each changelog. |
| `scripts/score.py` | Checks an agent's changelogs against the answer keys. |
| `scripts/report.py` | Builds `evals/REPORT.md` from the results. |

## About the test specs

The public specs are downloaded when you run setup, and they're never committed, because neither publisher states a license for redistributing them. A script makes the changes in the test cases. They aren't real releases of either API, and the changelogs and questions in the results aren't about real releases. The test results grade the skill, not those APIs.

## License

This project is licensed under the MIT License. For details, see [LICENSE](LICENSE).
