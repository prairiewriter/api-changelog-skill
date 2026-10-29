# Use the skill in a release

This guide explains how to draft an API changelog for a release with the api-changelog skill, from setup to publishing. Commands are given for macOS, Linux, and Windows.

The skill creates a draft. The technical writer reviews the draft with the engineers who own the spec, and then the writer updates and publishes the changelog.

## Review requirements

The skill's output is a draft. Don't publish it until a technical writer and an engineer who owns the spec have both reviewed it. Each reviewer is responsible for different things:

| Reviewer | Responsible for | Not responsible for |
|---|---|---|
| Technical writer | Whether the changelog matches the spec: every change is covered, each change is in the right section, nothing is invented, and the entries follow the style guide. | Deciding how the API behaves, or whether the spec is right. |
| Engineer who owns the spec | Answering the Needs review questions, confirming any statement about API behavior, and confirming that the spec is right. | Wording and style. |

A changelog is ready to publish when all of the following are true:

- The writer has checked every entry against both versions of the spec.
- Engineering has answered every Needs review question, and the answers are reflected in the entries.
- The Needs review section is deleted.
- The version and release date are added.
- Both reviewers have approved the final text.

## Set up the skill

Complete the steps in the following sections once for each project where you use the skill.

### Install an agent

The skill works in any coding agent that supports [Agent Skills](https://agentskills.io). It was tested in these agents:

- [Claude Code](https://docs.claude.com/en/docs/claude-code/overview)
- [Codex CLI](https://github.com/openai/codex)

### Install oasdiff

The skill needs oasdiff version 1.15.0 or later (for OpenAPI 3.1) on your `PATH`. Install it in one of these ways:

| System | Command |
|---|---|
| macOS, with Homebrew | `brew install oasdiff` |
| macOS or Linux | `curl -fsSL https://raw.githubusercontent.com/oasdiff/oasdiff/main/install.sh \| sh` |
| Any system, with Go | `go install github.com/oasdiff/oasdiff@latest` |
| Windows | From the [oasdiff releases page](https://github.com/oasdiff/oasdiff/releases), download the `windows` `.tar.gz` file for your processor. Extract it with `tar -xzf`, and add the folder that contains `oasdiff.exe` to your `PATH`. |

To confirm that oasdiff is installed, check its version:

```sh
oasdiff --version
```

The command prints the installed version.

### Install the skill

Copy the `skills/api-changelog/` folder from this repository into the project where you'll work, usually your API repository or docs repository. The folder to copy it to depends on your agent:

| Agent | Copy it to |
|---|---|
| Claude Code | `.claude/skills/api-changelog/` |
| Codex CLI | `.agents/skills/api-changelog/` |

For example, to install the skill for Claude Code, run these commands from your project's root folder.

macOS or Linux:

```sh
mkdir -p .claude/skills
cp -R REPOSITORY_PATH/skills/api-changelog .claude/skills/
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force .claude\skills | Out-Null
Copy-Item -Recurse REPOSITORY_PATH\skills\api-changelog .claude\skills\
```

Replace `REPOSITORY_PATH` with the path to your copy of this repository.

To confirm that the skill is installed, start the agent in your project and ask `What skills do you have?`. The list includes `api-changelog`.

### Customize the style guide

In the folder that you copied, open `api-changelog/references/changelog-style.md`, and change it to match your team's changelog:

- **Sections**: which headings you use, and what goes under each one.
- **Entries**: how each entry starts and how it's worded.
- **Breaking changes**: what counts as breaking, for example whether a new enum value in a response breaks clients.

The skill follows whatever the style guide says. If your team doesn't have a changelog style yet, the style guide in this repository is a reasonable start.

## Draft a changelog for a release

For each release, complete the steps in the following sections.

### Get both versions of the spec

You need two files: the spec as it was at the last release (the base), and the spec for this release (the revision). This guide uses `openapi-base.yaml` for the base and `openapi.yaml` for the revision.

If your spec is in Git, get the base from the last release tag.

macOS or Linux:

```sh
git show RELEASE_TAG:SPEC_PATH > openapi-base.yaml
```

Windows (PowerShell): PowerShell 5.1's `>` operator saves files in UTF-16, so run the command through `cmd`:

```powershell
cmd /c "git show RELEASE_TAG:SPEC_PATH > openapi-base.yaml"
```

Replace the following:

- `RELEASE_TAG`: the Git tag of the last release, such as `v1.4.0`.
- `SPEC_PATH`: the path to the spec in the repository, such as `openapi.yaml`.

The revision is usually the spec as it is on the release branch.

### Draft the changelog

To draft the changelog, start the agent in your project (`claude` or `codex`), and give it this prompt:

```text
Use the api-changelog skill. Write a changelog comparing openapi-base.yaml (base) to openapi.yaml (revision). Save it as changelog-draft.md.
```

The agent might ask for permission to run oasdiff and to save the file. Allow both. If it asks to read files that aren't related to the spec, deny the request.

To draft the changelog without an interactive session in Claude Code, run this command:

```sh
claude -p "Use the api-changelog skill. Write a changelog comparing openapi-base.yaml (base) to openapi.yaml (revision). Save it as changelog-draft.md." --allowedTools "Bash(oasdiff *)" "Read" "Grep" "Glob" "Write"
```

The draft has up to four sections (Breaking changes, New, Changed, and Deprecated), followed by Needs review. The skill leaves out sections that have no entries.

### Check the draft

The writer checks whether the draft matches both versions of the spec. Whether the API itself is right is a question for Engineering.

To have the facts next to the draft, run oasdiff yourself:

```sh
oasdiff changelog openapi-base.yaml openapi.yaml --format text
```

Then check the following:

- **Coverage**: each change in the oasdiff output appears in the draft. The exception is documentation-only edits, which the skill leaves out on purpose.
- **Accuracy**: each entry matches a change in the spec, and nothing is invented.
- **Sections**: anything that can break a client is under Breaking changes. If the draft lists a change as breaking that oasdiff rates lower, the entry explains why.
- **Statements about behavior**: look for sentences such as "Requests without it may be rejected." The spec rarely says that. Keep such statements only if Engineering confirms them.

Fix what you can from the spec. Add anything that you can't settle to the Needs review list.

### Review the draft with Engineering

Take the Needs review list to the engineers who own the spec. The list is the agenda: each item is a question that only they can answer, such as what replaces a removed endpoint, or whether a removal needs a deprecation period first.

Some answers change the changelog. Others show that the spec needs to be fixed before the release. In that case, the spec changes first, and you draft the changelog again.

### Finish the changelog

To finish the changelog, do the following:

1. Make all the changes at once: update entries with Engineering's answers, and add the steps that clients need to take.
2. Delete the Needs review section. A published changelog doesn't contain open questions.
3. Add the version and date. The skill doesn't add them, because it can't know them.
4. Add the changelog to your release notes, next to the changes that aren't in the spec, such as features, fixes, and UI changes.

### Publish through a pull request

If your docs are published from a Git repository, publish the changelog through a pull request. The pull request is the review cycle, and merging it publishes the changelog through your existing docs pipeline. No other automation is needed.

To publish through a pull request, do the following:

1. Add the draft to your changelog file on a new branch, and open a pull request.
2. Request reviews from the technical writer and from an engineer who owns the spec.
3. Resolve the Needs review questions in the pull request, and update the entries.
4. After both reviewers approve, merge the pull request.

To make sure that the review happens, set up these safeguards:

- **Required approvals**: in your repository's branch protection settings, require approvals before merging. Confirm that the settings require both the writer's approval and an engineer's approval. For example, in GitHub, if the rule requires one approval, either reviewer's approval is enough to merge.
- **A check for open questions**: add a check that fails while the changelog still has a Needs review section. For example, this GitHub Actions workflow fails if the section is present:

  ```yaml
  name: Changelog review
  on: pull_request
  jobs:
    open-questions:
      runs-on: ubuntu-latest
      steps:
        - uses: actions/checkout@v4
        - name: Fail if the changelog has open questions
          run: |
            if grep -q "^## Needs review" CHANGELOG_PATH; then
              echo "Answer the Needs review questions and delete the section before merging."
              exit 1
            fi
  ```

  Replace `CHANGELOG_PATH` with the path to your changelog file.

## Tips

These tips come from testing the skill:

- **Large specs**: the skill searches the spec files instead of reading them whole. In testing, it handled a spec of several megabytes.
- **Different drafts in different runs**: agents don't give the same answer every time. Keep the draft that you reviewed, and don't generate it again after the review.
- **A missing oasdiff that isn't missing**: if the agent says that oasdiff is missing, but `oasdiff --version` works in your terminal, ask the agent to run `oasdiff --version` by itself. In testing, Codex CLI sometimes misread a combined command and stopped. The skill is designed to stop rather than guess when oasdiff isn't available.
