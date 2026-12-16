# Use the skill in a release

This guide explains how to draft an API changelog for a release with the api-changelog skill, from setup to publishing. Commands are given for macOS, Linux, and Windows.

The skill writes two files: a changelog draft, and a review file with the questions for Engineering and the evidence for each entry. The review file is internal and is never published. The technical writer reviews the draft with the engineers who own the spec, and then the writer updates and publishes the changelog.

## Review requirements

The skill's output is a draft. Don't publish it until a technical writer and an engineer who owns the spec have both reviewed it. Each reviewer is responsible for different things:

| Reviewer | Responsible for | Not responsible for |
|---|---|---|
| Technical writer | Whether the changelog matches the spec: every change is covered, each change is in the right section, nothing is invented, and the entries follow the style guide. | Deciding how the API behaves, or whether the spec is right. |
| Engineer who owns the spec | Answering the questions in the review file, confirming any statement about API behavior, deciding whether each change belongs in the public changelog, and confirming that the spec is right. | Wording and style. |

A changelog is ready to publish when all of the following are true:

- The writer has checked every entry against both versions of the spec.
- Engineering has answered every question in the review file, the answers are reflected in the entries, and every box in the review file is checked.
- Any change that Engineering doesn't want announced is removed from the changelog.
- The version and release date are added.
- Both reviewers have approved the final text.

## Set up the skill

Complete the steps in the following sections once for each project where you use the skill.

### Install an agent

The skill works in any coding agent that supports [Agent Skills](https://agentskills.io). It was tested in these agents:

- [Claude Code](https://docs.claude.com/en/docs/claude-code/overview)
- [Codex CLI](https://github.com/openai/codex)

### Install oasdiff

The skill needs oasdiff version 1.35.0 or later on your `PATH`. Earlier versions have security flaws (see [Security](#security)), so the skill's scripts refuse to run with them. Install it in one of these ways:

| System | Command |
|---|---|
| macOS, with Homebrew | `brew install oasdiff` |
| macOS or Linux | From the [oasdiff releases page](https://github.com/oasdiff/oasdiff/releases), download the `.tar.gz` file for your system and `checksums.txt`. Check the file with `sha256sum -c checksums.txt --ignore-missing`, then extract it and put `oasdiff` on your `PATH`. |
| Any system, with Go | `go install github.com/oasdiff/oasdiff@latest` |
| Windows | From the [oasdiff releases page](https://github.com/oasdiff/oasdiff/releases), download the `windows` `.tar.gz` file for your processor and `checksums.txt`. Compare `(Get-FileHash FILE).Hash` with the file's line in `checksums.txt`. Extract it with `tar -xzf`, and add the folder that contains `oasdiff.exe` to your `PATH`. |

To confirm that oasdiff is installed, check its version:

```sh
oasdiff --version
```

The command prints the installed version. It must be 1.35.0 or later.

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

### Check the setup

To check that everything is in place, run the skill's setup check from your project's root folder. Use the path where you copied the skill:

```sh
python .claude/skills/api-changelog/scripts/changelog_tool.py doctor
```

It checks Python, oasdiff and its version, and Git, and shows where the skill is installed. If something's missing, it says how to fix it.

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

If your spec is in Git, you can skip saving the base spec and name the release tag instead:

```text
Use the api-changelog skill. Write a changelog for openapi.yaml since the v1.4.0 tag. Save it as changelog-draft.md.
```

The agent might ask for permission to run the skill's script, to run oasdiff, and to save the files. Allow those. If it asks to run any other Python, or to read files that aren't related to the spec, deny the request.

To skip those prompts safely, allow only the skill's script, by its exact path, and oasdiff. For Claude Code, add these rules to your project's `.claude/settings.json`:

```json
{
  "permissions": {
    "allow": [
      "Bash(python .claude/skills/api-changelog/scripts/changelog_tool.py *)",
      "Bash(oasdiff *)"
    ]
  }
}
```

Don't allow `Bash(python *)`. That lets the agent run any Python code, and a spec is outside content that could try to make it do so. If your system runs Python as `python3` or `py`, add the same rule with that command.

To draft the changelog without an interactive session in Claude Code, run this command:

```sh
claude -p "Use the api-changelog skill. Write a changelog comparing openapi-base.yaml (base) to openapi.yaml (revision). Save it as changelog-draft.md." --allowedTools "Bash(oasdiff *)" "Bash(python .claude/skills/api-changelog/scripts/changelog_tool.py *)" "Read" "Grep" "Glob" "Write" "Edit"
```

On some systems the Python command is `python3` or `py`. Use the one that your system uses in the rule.

The skill does the following:

1. Runs `scripts/changelog_tool.py prepare`, which runs oasdiff, stops on any error, and saves the facts in `changelog-draft.facts.json`.
2. Writes the changelog and the review file.
3. Runs `scripts/changelog_tool.py check`, and fixes what it reports. The check confirms that both files exist and are UTF-8, that the review file has the right format, that nothing internal is in the changelog, and that every name in code format exists in the specs. It also confirms that every change oasdiff found has an entry in a changelog section that names its endpoint, or a question in the review file. A mention elsewhere, such as in the review file's evidence, doesn't count.

The agent then tells you what the check reported. You can run the check yourself at any time:

```sh
python .claude/skills/api-changelog/scripts/changelog_tool.py check changelog-draft.md
```

The check confirms that the draft is complete and well-formed. It doesn't confirm that each sentence is right; that's the review below.

The skill writes three files:

- `changelog-draft.md`: the changelog, with up to four sections (Breaking changes, New, Changed, and Deprecated). The skill leaves out sections that have no entries.
- `changelog-draft.review.md`: the review file. It has the questions for Engineering, as checkboxes, and the oasdiff level and rule ID for each entry. It's internal. Don't publish it, and don't copy it into your docs.
- `changelog-draft.facts.json`: oasdiff's output, which the check uses. It's internal too.

### Check the draft

The writer checks whether the draft matches both versions of the spec. Whether the API itself is right is a question for Engineering.

Start with the sentences that most often go beyond the spec. To list them, run:

```sh
python .claude/skills/api-changelog/scripts/changelog_tool.py claims changelog-draft.md
```

It lists every line that claims something a spec rarely states: how the server behaves, what a response contains, a reason, a migration step, a date, or a version. Keep each line only if the spec states it or Engineering confirms it. The list is keyword-based, so it can miss a claim worded another way, and it flags some sentences that are fine. It never fails; it only tells you where to look first.

To have the facts next to the draft, run oasdiff yourself:

```sh
oasdiff changelog openapi-base.yaml openapi.yaml --format text
```

Then check the following:

- **Coverage**: each change in the oasdiff output appears in the draft. The exception is documentation-only edits, which the skill leaves out on purpose.
- **Accuracy**: each entry matches a change in the spec, and nothing is invented.
- **Sections**: anything that can break a client is under Breaking changes. If the draft lists a change as breaking that oasdiff rates lower, the review file says why.
- **Evidence**: the oasdiff level and rule ID in the review file match your oasdiff output.
- **Statements about behavior**: look for sentences such as "Requests without it may be rejected." The spec rarely says that. Keep such statements only if Engineering confirms them.

Fix what you can from the spec. Add anything that you can't settle to the review file as a new question.

### Review the draft with Engineering

Take the review file to the engineers who own the spec. The questions are the agenda: each one is something only they can answer, such as what replaces a removed endpoint, whether a removal needs a deprecation period first, or whether a change that looks internal belongs in the public changelog.

Some answers change the changelog. Others show that the spec needs to be fixed before the release. In that case, the spec changes first, and you draft the changelog again.

### Finish the changelog

To finish the changelog, do the following:

1. Make all the changes at once: update entries with Engineering's answers, add the steps that clients need to take, and remove any change that Engineering doesn't want announced.
2. In the review file, check the box for each answered question: change `- [ ]` to `- [x]`. Keep the file as the record of the review, outside your published docs.
3. Add the version and date. The skill doesn't add them, because it can't know them.
4. Add the changelog to your release notes, next to the changes that aren't in the spec, such as features, fixes, and UI changes.

### Render the changelog (optional)

If your docs platform renders Markdown, such as a docs-as-code site, publish the Markdown changelog and skip this step. To publish the changelog as a standalone web page, render it with the script that comes with the skill. The script needs Python 3 and nothing else.

Run this command from the folder with the changelog. Replace `SKILL_PATH` with the path to the skill folder, such as `.claude/skills/api-changelog`:

```sh
python SKILL_PATH/scripts/render_changelog.py changelog-draft.md
```

The script writes `changelog-draft.html`, a single file with the stylesheet embedded. Before it renders, it checks that nothing internal can be published:

- The review file exists next to the changelog and has a questions heading. Without it, the script can't tell whether the questions were answered.
- Every question in the review file is checked.
- The changelog has no Needs review or Questions section.
- The changelog doesn't mention oasdiff or quote an oasdiff rule.

If a check fails, the script lists the problems, writes nothing, and exits with status 1. To preview a changelog that's still in review, add `--draft`. A draft page has a banner that says it isn't for publication.

To apply your branding, edit the variables at the top of `SKILL_PATH/assets/changelog.css`: the brand color, the fonts, and the color for each section. To use a different stylesheet, add `--css PATH`.

### Publish through a pull request

If your docs are published from a Git repository, publish the changelog through a pull request. The pull request is the review cycle, and merging it publishes the changelog through your existing docs pipeline. No other automation is needed.

To publish through a pull request, do the following:

1. Add the draft to your changelog file on a new branch, and open a pull request. Don't add the review file to the docs. If you want the review on record, link it or paste the answered questions in the pull request.
2. Request reviews from the technical writer and from an engineer who owns the spec.
3. Resolve the questions, and update the entries.
4. After both reviewers approve, merge the pull request.

To make sure that the review happens, set up these safeguards:

- **Required approvals**: in your repository's branch protection settings, require approvals before merging. Confirm that the settings require both the writer's approval and an engineer's approval. For example, in GitHub, if the rule requires one approval, either reviewer's approval is enough to merge.
- **A check for internal notes**: add a check that fails if the changelog contains anything internal. For example, this GitHub Actions workflow fails if the changelog has a Needs review section, mentions oasdiff, or quotes an oasdiff rule:

  ```yaml
  name: Changelog review
  on: pull_request
  jobs:
    internal-notes:
      runs-on: ubuntu-latest
      steps:
        - uses: actions/checkout@v4
        - name: Fail if the changelog contains internal notes
          run: |
            if grep -Eqi "^#+ .*(needs review|questions)|oasdiff|(error|warning|info) \[[a-z0-9-]+\]" CHANGELOG_PATH; then
              echo "Remove internal notes from the changelog before merging. They belong in the review file."
              exit 1
            fi
  ```

  Replace `CHANGELOG_PATH` with the path to your changelog file.

## Tell the docs team when the spec changes

Writers often don't hear about a spec change until after the release. You can fix that without an agent or an API key. In a public repository, GitHub Actions runs are free; in a private repository, each run uses Actions minutes from your plan:

- **Ask the docs team to review spec changes.** Add a rule to your repository's `CODEOWNERS` file so that GitHub asks the docs team to review every pull request that changes the spec. For example, `/openapi.yaml @your-org/docs` asks the `docs` team. Replace the path and the team with yours.
- **Show what changed.** Copy [`.github/workflows/spec-change-alert.yml`](../.github/workflows/spec-change-alert.yml) from this repository to your API repository's `.github/workflows/` folder, and change `SPEC` and the path under `paths` to your spec. On each pull request that changes the spec, it runs oasdiff, shows the changes in the pull request's checks, and warns if any change is breaking.

The writer then runs the skill to draft the changelog. The alert finds out what changed; the skill writes it up.

## Security

The specs you compare are input from other people, and oasdiff runs on your computer or in CI. These settings keep that safe:

- **oasdiff 1.35.0 or later.** In 2026, advisories CVE-2026-53508 and CVE-2026-134818 reported that earlier versions could follow a `$ref` to another file or a URL even when told not to. Version 1.35.0 has the fixes. The skill's scripts refuse to run with an earlier version, and `doctor` reports it.
- **External references are off.** By default, oasdiff follows a `$ref` to another file or a URL, so a spec could make it read a local file or reach an internal address. The skill's `prepare` script turns that off. If your spec is split across files and you trust both versions, run `prepare` with `--allow-external-refs`. The agent asks you before it adds the option.
- **The alert treats pull requests as untrusted.** The spec-change alert workflow turns off external references, doesn't keep the GitHub token in the checkout, pins each action to a commit, and installs a pinned oasdiff release that it checks against the published checksum. If your spec is split across files and only trusted people can open pull requests, you can remove `--allow-external-refs=false` from the workflow.
- **Never use `--open` with a private spec.** That oasdiff option uploads the comparison to oasdiff.com. The skill's scripts don't use it.

## Tips

These tips come from testing the skill:

- **Large specs**: the skill searches the spec files instead of reading them whole. In testing, it handled a spec of several megabytes.
- **Different drafts in different runs**: agents don't give the same answer every time. Keep the draft that you reviewed, and don't generate it again after the review.
- **A missing oasdiff that isn't missing**: if the agent says that oasdiff is missing, but `oasdiff --version` works in your terminal, ask the agent to run `oasdiff --version` by itself. In testing, Codex CLI sometimes misread a combined command and stopped. The skill is designed to stop rather than guess when oasdiff isn't available.
