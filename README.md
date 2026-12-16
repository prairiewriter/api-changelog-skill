# api-changelog-skill

An [Agent Skill](https://agentskills.io) that tells technical writers what changed in an API. It compares two versions of your OpenAPI specification (spec), the version from your last release and the version for your next one, and writes two files: a changelog draft, and a separate review file with the questions that Engineering needs to answer before you publish. The skill flags breaking changes, including some that the diff tool rates as minor.

## The problem

Engineers change the spec, but they don't always tell the docs team. When the writer doesn't hear about a change, the users don't either. Breaking changes break their integrations without warning, and improvements go unused because nobody announced them. For a payments API, that means failed transactions, support tickets, and lost trust.

Writers are often asked, "What changed in this release?" Answering means comparing two long spec files by hand, and the most costly mistakes are the easiest to make: a breaking change described as minor, a removed field that nobody mentioned, or a parameter that quietly became required. And not every change should be announced, so someone has to ask Engineering what's public.

## What the skill does

An Agent Skill is a folder of instructions that an AI coding agent, such as Claude Code or Codex CLI, loads when a task calls for it. This skill teaches the agent to write an API changelog. When you give the agent the old and new versions of your spec, the skill has it do the following:

1. Run [oasdiff](https://github.com/oasdiff/oasdiff), an open source tool that compares OpenAPI specs, to find every change.
2. Check each change against both versions of the spec.
3. Write a changelog for developers, with breaking changes first, and for each breaking change, what a client has to do.
4. Write a separate review file: everything it couldn't confirm from the spec, written as questions for the engineers who own the API, plus the oasdiff evidence for each entry. Keeping the questions in their own file means they can't be published with the changelog by accident.

After the review, a script that comes with the skill can render the changelog as a styled web page, with a stylesheet that you edit for your branding. The script refuses to render while any question is open, or when the review file is missing.

The skill drafts. People decide what gets published.

## Why not use oasdiff alone?

The skill relies on oasdiff to find the changes. The oasdiff tool can write a changelog itself, and it has a GitHub Action that checks for breaking changes. The skill adds what a diff tool can't do:

- **Judgment about what breaks clients**: oasdiff rates some changes as `info` even though they break any client that depends on them.
- **Entries that a developer can act on**: the entries are grouped the way your changelog is, in your team's style.
- **Questions instead of guesses**: when the spec doesn't say something that a developer needs, the skill asks.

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

The output has no errors and no warnings, so an `oasdiff breaking` check in continuous integration (CI) passes. But any client that reads `createdAt` breaks. Here's the draft that Claude Code wrote with the skill. In the tested version of the skill, the questions and the oasdiff notes were part of the changelog. The current version moves them to the review file (see [Limitations](#limitations)).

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
3. The writer reviews the questions in the review file with the engineers who own the spec. That list is the meeting agenda, and it includes whether each change should be announced.
4. The writer makes all the changes at once and publishes the changelog.

The draft must not be published until both the technical writer and an engineer who owns the spec have reviewed it. If your docs are in a Git repository, the review can happen in a pull request, and merging the pull request publishes the changelog.

For details about each step and the review requirements, see [Use the skill in a release](docs/workflow.md).

### Spec quality

The review questions often point to gaps in the spec itself. In the test cases, they flagged a new endpoint with no security defined, and a required parameter that still declared a default value. The test script made both changes, so these are gaps in the changed test specs, not in the published APIs, but they're the kind of gap a real release has. Gaps like these are cheaper to fix before a release.

## When the skill isn't a fit

The skill isn't a good fit in these cases:

- **No OpenAPI spec**: the skill needs one.
- **A spec that doesn't match the API**: the skill describes what the spec says, so an out-of-date spec gives you an accurate changelog of the wrong API.
- **Changes that don't reach the spec**: if most of your changes are behavior changes behind the same endpoints, the spec doesn't show them.

## Get started

Setup consists of installing oasdiff and Python, and copying one folder. The real work is making the style guide match your team's changelog.

To start using the skill, do the following:

1. Install oasdiff version 1.35.0 or later, and Python 3.8 or later. Earlier versions of oasdiff have security flaws, so the scripts refuse them. On macOS, run `brew install oasdiff`. For Linux and Windows, see [Install oasdiff](docs/workflow.md#install-oasdiff).
2. Copy the `skills/api-changelog/` folder into your project: to `.claude/skills/api-changelog/` for Claude Code, or to `.agents/skills/api-changelog/` for Codex CLI.
3. Check the setup. From your project's root folder, run `python .claude/skills/api-changelog/scripts/changelog_tool.py doctor` (or the `.agents` path for Codex CLI). It says what's missing and how to fix it.
4. In the folder that you copied, edit `references/changelog-style.md` to match your changelog: the sections, how entries are worded, and what counts as breaking.
5. Ask the agent for a changelog. Name the two versions of your spec, or a release tag and the spec:

   ```text
   Use the api-changelog skill. Write a changelog comparing openapi-base.yaml (base) to openapi.yaml (revision). Save it as changelog-draft.md.
   ```

   ```text
   Use the api-changelog skill. Write a changelog for openapi.yaml since the v1.4.0 tag. Save it as changelog-draft.md.
   ```

   The agent runs a script that gets the facts from oasdiff, writes the changelog as `changelog-draft.md` and the questions as `changelog-draft.review.md`, then runs a second script that checks both files: nothing internal in the changelog, and every change oasdiff found is covered. It tells you what the check reported.

   The base spec, `openapi-base.yaml` here, is the spec from your last release. Engineering can usually give it to you, or you can download it from your docs portal. It's a working copy, so add it to your `.gitignore`. If your spec is JSON, save it as `openapi-base.json` and use that name.
6. Before you review, list the sentences that need a closer look: `python .claude/skills/api-changelog/scripts/changelog_tool.py claims changelog-draft.md`. It lists every line that claims something a spec rarely states, such as how the server behaves, a date, or a reason. Keep each one only if the spec states it or Engineering confirms it.
7. Review the draft with the engineers who own the spec before you publish it. For what each reviewer checks, see [Review requirements](docs/workflow.md#review-requirements).
8. Optional: to publish a standalone web page, render the reviewed changelog with `python .claude/skills/api-changelog/scripts/render_changelog.py changelog-draft.md`. For branding and the checks the script runs, see [Render the changelog](docs/workflow.md#render-the-changelog-optional).

The commands are the same in Windows PowerShell. If your system runs Python as `python3` or `py`, use that name instead of `python`.

For the full workflow, including installation on macOS, Linux, and Windows, getting the base spec from Git, and reviewing the draft with Engineering, see [Use the skill in a release](docs/workflow.md).

## How the skill was tested

The tests ran the skill in two agents, Claude Code and Codex CLI. To show that the skill isn't tied to one API, the tests used the specs of three different APIs: a small invented API, and the public APIs of Trustly North America and Payabli. In use, you run the skill on one spec at a time. A script made the same changes to each spec and wrote an answer key for each case:

| Change | What it tests |
|---|---|
| Endpoint removed | Listed as breaking. |
| Endpoint added | Listed as new, not breaking. |
| Optional query parameter made required | Listed as breaking, with what clients need to send. |
| Optional query parameter added | Listed as new, not breaking. |
| Endpoint deprecated | Listed as deprecated, with no invented sunset date or replacement. |
| Documentation-only change | Nothing listed. |
| Optional response field removed | The judgment call: oasdiff rates it `info`, but clients that read the field break. |
| Several changes at once | Six of the changes above in one release, each in its own section, the closest case to a real release. |

That's 24 cases for each agent, 48 runs in all. Each run took place in its own folder, outside the repository, with only the two specs and the skill, so neither agent could see the other's work. The tests checked each run in three ways:

1. **The skill's own check**: in every run, the agent ran `changelog_tool.py check` and fixed what it reported.
2. **Automatic scoring**: is each change in the right section, does every change oasdiff found have an entry or a question, is anything internal in the changelog, and are the files well formed?
3. **The session logs**: each log records the commands the agent ran, so the results don't depend on what the agent says it did.

### Results

These are the results of the final run, in December 2026. For every case, see the [eval report](evals/REPORT.md). For what changed between runs, see [the findings](evals/findings.md).

- **All 48 runs passed the automatic checks**: 24 of 24 in Claude Code, and 24 of 24 in Codex CLI. No file was saved in the wrong folder or in the wrong encoding.
- **The logs prove both agents checked their own work**: in all 48 runs, the agent ran `prepare`, and the skill's check passed in its own session.
- **The check catches real failures**: in the run before the final one, on a version with a looser check, Codex CLI left out the changelog on the case where it had failed before. The check caught it, and Codex fixed it before it finished. In the final run, the check found nothing to fix.
- **A writer reviewed 6 of the 48 changelogs by hand**: one of each kind of change, from both agents and all three specs. 3 passed and 3 were minor, with no fails. No change was missing, in the wrong section, or invented. All three minors were about wording: a vague entry, entries thinner than the spec allows, and an internal note left in a public entry. The automatic checks can't catch those. The verdicts are in the Writer review column of each agent's `scores.md`.

The tests also found problems that reading the output wouldn't have:

- **An error reported as "a warning"**: in October, Claude Code reported an oasdiff error as "a warning" in three runs out of three. The cause wasn't a hallucination. The oasdiff Markdown output marks errors with a `:warning:` icon and doesn't print the level. The skill now uses the oasdiff text output and quotes the level and rule ID exactly.
- **Test runs that weren't independent**: until December, both agents ran in the same folders and could see each other's output. One agent printed the other's review file. The runs are now isolated, and every result in this README comes from isolated runs.
- **An agent that misreported its own work**: before the skill had its check, Codex CLI saved files in the wrong folder in 3 of 21 runs and reported the right path, and once reported writing a changelog that didn't exist. That's why the skill now has a script that checks the files, not the agent's report.

## How I built it

I built the skill with Claude, in chat and in Claude Code. The agent wrote much of the code and the first drafts. I set the goals, asked for criticism, checked its claims against the tools, and decided what shipped. For real examples of those sessions, see [How I worked with the agent](docs/working-with-the-agent.md).

## Security

The skill turns off oasdiff's external references by default, requires oasdiff 1.35.0 or later, and never uploads specs. The alert workflow pins its actions and checks oasdiff's checksum. For details, see [Security](docs/workflow.md#security).

## Limitations

The skill and its tests have these limitations:

- **Invented releases**: the test releases are made by a script, including the several-changes case. The tests don't show how the skill handles a real release, or how much time it saves.
- **A small human review**: one writer, who also built the skill, reviewed 6 of the 48 changelogs. An AI gave a second opinion after each verdict was written, and 2 verdicts changed from pass to minor after it. A review by another writer, on more cases, would be stronger. A first attempt showed that the original review packet was too hard to use, so the packets were redesigned: see [Review a sample by hand](evals/README.md#review-a-sample-by-hand).
- **The claims list is keyword-based**: `changelog_tool.py claims` finds sentences by words such as "may", "will", "returns", and "because", and by dates and versions. It can miss a claim worded another way, and it flags some sentences that are fine. It's a reading list, not a check.
- **One run for each case**: the tests don't show how much the output varies from run to run.
- **No automatic drafts**: the skill doesn't run on its own. A [spec change alert](docs/workflow.md#tell-the-docs-team-when-the-spec-changes) tells the docs team what changed on every pull request that changes the spec, with oasdiff and no AI. Running the skill itself in CI, to draft the changelog on the pull request, needs an API key or a Claude subscription token, and each run uses tokens or the subscription's allowance, so it's designed but not built or tested.
- **Coverage is checked by endpoint**: a change counts as covered when an entry or a question names its endpoint. The check can't tell whether the entry describes the change correctly.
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
| `skills/api-changelog/` | The skill: `SKILL.md`, the style guide, the render script, and the stylesheet. |
| `skills/api-changelog/scripts/changelog_tool.py` | The skill's setup check (`doctor`), the scripts the agent runs before and after writing (`prepare` and `check`), and the reviewers' list of sentences to confirm (`claims`). |
| `skills/api-changelog/assets/changelog.css` | The stylesheet for the rendered changelog. Edit its variables for your branding. |
| `docs/workflow.md` | How to use the skill in a release, on macOS, Linux, or Windows. |
| `docs/working-with-the-agent.md` | Real examples of how I worked with the agent while building the skill. |
| `AGENTS.md`, `CLAUDE.md` | Instructions for agents that change this repository, including a security review whenever a tool is added or upgraded. |
| `examples/sample-release/` | A sample changelog that the skill wrote, with both versions of the spec. |
| `evals/` | The tests: how to run them, the grader prompt, the results, and the report. |
| `scripts/setup.ps1` | Test setup on Windows: downloads oasdiff and the public specs, and builds the cases. |
| `scripts/make_cases.py` | Builds test cases by making one controlled change to a spec. |
| `scripts/check_cases.py` | Confirms that oasdiff sees each case's change, so the answer keys are right. |
| `scripts/run-evals.ps1` | Runs the cases in Claude Code or Codex CLI. |
| `scripts/grade.ps1` | Has a second agent grade each changelog. |
| `scripts/score.py` | Checks an agent's changelogs against the answer keys. |
| `scripts/report.py` | Builds `evals/REPORT.md` from the results. |
| `scripts/test_render.py` | Tests for the render script. |
| `scripts/test_tool.py` | Tests for `changelog_tool.py`, including one against the real oasdiff. |
| `scripts/test_score.py` | Tests for the scoring script. |
| `scripts/review_packet.py` | Builds a packet for each case that you review by hand, and copies your verdicts into `scores.md`. |
| `scripts/test_review_packet.py` | Tests for the review packet script. |
| `.github/workflows/spec-change-alert.yml` | Tells the docs team what changed when a pull request changes the spec. Uses oasdiff, not an agent. |

## About the test specs

The public specs are downloaded when you run setup, and they're never committed, because neither publisher states a license for redistributing them. A script makes the changes in the test cases. They aren't real releases of either API, and the changelogs and questions in the results aren't about real releases. The test results grade the skill, not those APIs.

## License

This project is licensed under the MIT License. For details, see [LICENSE](LICENSE).
