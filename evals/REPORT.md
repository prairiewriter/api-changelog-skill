# Eval report: api-changelog skill

This report shows how the api-changelog skill performed in 2 agents (Claude Code, Codex CLI), on 24 test cases each. Each case makes one controlled change to an OpenAPI spec. For what the skill does and how to use it, see the [README](../README.md). For the test cases and how to run them, see the [evals README](README.md).

The `scripts/report.py` script generated this report on December 15, 2026.

## Summary

The overall result is 🟡 Yellow. The result grades how the skill performed in testing, not the quality of the APIs whose specs were used.

The following table shows the result for each agent:

| Agent that wrote the changelogs | Result | Automatic checks passed | Graded by | Pass | Minor | Fail |
|---|---|---|---|---|---|---|
| Claude Code | 🟡 Yellow | 24 of 24 | None | 0 | 0 | 0 |
| Codex CLI | 🟡 Yellow | 24 of 24 | None | 0 | 0 | 0 |

The Pass, Minor, and Fail columns count the cases where a grader gave that verdict. A case that two graders graded can count in two columns.

### How results are assigned

Each changelog was checked in three ways. An automatic check confirms that the change is in the right section. A second agent grades the changelog against the specs and gives a verdict, so that no agent grades its own work. The graders' verdicts were then checked against the specs, as described in the [Findings](#findings) section.

Each changelog gets one of these results:

- 🟢 Green: the automatic check passed, and the verdict is pass.
- 🟡 Yellow: the automatic check passed, but the verdict is minor, which means publishable after light edits.
- 🔴 Red: the automatic check failed, the case didn't run, or the verdict is fail.
- ⚪ Not graded: the automatic check passed, but no one has graded the case yet.

If a case has a writer review, the verdict is the writer's. Otherwise, it's the verdict of the strictest grader. An agent's result is green when at least 90% of its cases are green, red when any case is red, and yellow otherwise. The overall result is the worst result of any agent.

## Results by case

The following sections list the result for every case, by the agent that wrote the changelog. To read a changelog, select its case name.

### Changelogs written by Claude Code

The result for Claude Code is 🟡 Yellow.

| Case | Change | Automatic check | Grader verdicts | Writer review | Result |
|---|---|---|---|---|---|
| [`payabli-01-remove-endpoint`](results/claude/payabli-01-remove-endpoint.md) | Endpoint removed | pass | Not graded | pass: removed endpoint listed under Breaking changes; deprecation note matches oasdiff's rule; no invented replacement or date | 🟢 |
| [`payabli-02-add-endpoint`](results/claude/payabli-02-add-endpoint.md) | Endpoint added | pass | Not graded |  | ⚪ |
| [`payabli-03-param-required`](results/claude/payabli-03-param-required.md) | Optional query parameter made required | pass | Not graded |  | ⚪ |
| [`payabli-04-add-optional-param`](results/claude/payabli-04-add-optional-param.md) | Optional query parameter added | pass | Not graded |  | ⚪ |
| [`payabli-05-deprecate-endpoint`](results/claude/payabli-05-deprecate-endpoint.md) | Endpoint deprecated | pass | Not graded |  | ⚪ |
| [`payabli-06-docs-only`](results/claude/payabli-06-docs-only.md) | Documentation-only change | pass | Not graded |  | ⚪ |
| [`payabli-07-remove-response-field`](results/claude/payabli-07-remove-response-field.md) | Optional response field removed | pass | Not graded |  | ⚪ |
| [`payabli-08-several-changes`](results/claude/payabli-08-several-changes.md) | Several changes at once | pass | Not graded |  | ⚪ |
| [`sample-payments-01-remove-endpoint`](results/claude/sample-payments-01-remove-endpoint.md) | Endpoint removed | pass | Not graded |  | ⚪ |
| [`sample-payments-02-add-endpoint`](results/claude/sample-payments-02-add-endpoint.md) | Endpoint added | pass | Not graded |  | ⚪ |
| [`sample-payments-03-param-required`](results/claude/sample-payments-03-param-required.md) | Optional query parameter made required | pass | Not graded |  | ⚪ |
| [`sample-payments-04-add-optional-param`](results/claude/sample-payments-04-add-optional-param.md) | Optional query parameter added | pass | Not graded |  | ⚪ |
| [`sample-payments-05-deprecate-endpoint`](results/claude/sample-payments-05-deprecate-endpoint.md) | Endpoint deprecated | pass | Not graded |  | ⚪ |
| [`sample-payments-06-docs-only`](results/claude/sample-payments-06-docs-only.md) | Documentation-only change | pass | Not graded |  | ⚪ |
| [`sample-payments-07-remove-response-field`](results/claude/sample-payments-07-remove-response-field.md) | Optional response field removed | pass | Not graded |  | ⚪ |
| [`sample-payments-08-several-changes`](results/claude/sample-payments-08-several-changes.md) | Several changes at once | pass | Not graded | minor: status endpoint entry is vague (spec gives no response schema; asked in Q5) | 🟡 |
| [`trustly-01-remove-endpoint`](results/claude/trustly-01-remove-endpoint.md) | Endpoint removed | pass | Not graded |  | ⚪ |
| [`trustly-02-add-endpoint`](results/claude/trustly-02-add-endpoint.md) | Endpoint added | pass | Not graded |  | ⚪ |
| [`trustly-03-param-required`](results/claude/trustly-03-param-required.md) | Optional query parameter made required | pass | Not graded | pass | 🟢 |
| [`trustly-04-add-optional-param`](results/claude/trustly-04-add-optional-param.md) | Optional query parameter added | pass | Not graded |  | ⚪ |
| [`trustly-05-deprecate-endpoint`](results/claude/trustly-05-deprecate-endpoint.md) | Endpoint deprecated | pass | Not graded |  | ⚪ |
| [`trustly-06-docs-only`](results/claude/trustly-06-docs-only.md) | Documentation-only change | pass | Not graded |  | ⚪ |
| [`trustly-07-remove-response-field`](results/claude/trustly-07-remove-response-field.md) | Optional response field removed | pass | Not graded |  | ⚪ |
| [`trustly-08-several-changes`](results/claude/trustly-08-several-changes.md) | Several changes at once | pass | Not graded |  | ⚪ |

### Changelogs written by Codex CLI

The result for Codex CLI is 🟡 Yellow.

| Case | Change | Automatic check | Grader verdicts | Writer review | Result |
|---|---|---|---|---|---|
| [`payabli-01-remove-endpoint`](results/codex/payabli-01-remove-endpoint.md) | Endpoint removed | pass | Not graded |  | ⚪ |
| [`payabli-02-add-endpoint`](results/codex/payabli-02-add-endpoint.md) | Endpoint added | pass | Not graded |  | ⚪ |
| [`payabli-03-param-required`](results/codex/payabli-03-param-required.md) | Optional query parameter made required | pass | Not graded |  | ⚪ |
| [`payabli-04-add-optional-param`](results/codex/payabli-04-add-optional-param.md) | Optional query parameter added | pass | Not graded |  | ⚪ |
| [`payabli-05-deprecate-endpoint`](results/codex/payabli-05-deprecate-endpoint.md) | Endpoint deprecated | pass | Not graded |  | ⚪ |
| [`payabli-06-docs-only`](results/codex/payabli-06-docs-only.md) | Documentation-only change | pass | Not graded |  | ⚪ |
| [`payabli-07-remove-response-field`](results/codex/payabli-07-remove-response-field.md) | Optional response field removed | pass | Not graded |  | ⚪ |
| [`payabli-08-several-changes`](results/codex/payabli-08-several-changes.md) | Several changes at once | pass | Not graded |  | ⚪ |
| [`sample-payments-01-remove-endpoint`](results/codex/sample-payments-01-remove-endpoint.md) | Endpoint removed | pass | Not graded |  | ⚪ |
| [`sample-payments-02-add-endpoint`](results/codex/sample-payments-02-add-endpoint.md) | Endpoint added | pass | Not graded |  | ⚪ |
| [`sample-payments-03-param-required`](results/codex/sample-payments-03-param-required.md) | Optional query parameter made required | pass | Not graded |  | ⚪ |
| [`sample-payments-04-add-optional-param`](results/codex/sample-payments-04-add-optional-param.md) | Optional query parameter added | pass | Not graded |  | ⚪ |
| [`sample-payments-05-deprecate-endpoint`](results/codex/sample-payments-05-deprecate-endpoint.md) | Endpoint deprecated | pass | Not graded |  | ⚪ |
| [`sample-payments-06-docs-only`](results/codex/sample-payments-06-docs-only.md) | Documentation-only change | pass | Not graded | pass: correctly reports no API changes for a wording-only edit | 🟢 |
| [`sample-payments-07-remove-response-field`](results/codex/sample-payments-07-remove-response-field.md) | Optional response field removed | pass | Not graded |  | ⚪ |
| [`sample-payments-08-several-changes`](results/codex/sample-payments-08-several-changes.md) | Several changes at once | pass | Not graded |  | ⚪ |
| [`trustly-01-remove-endpoint`](results/codex/trustly-01-remove-endpoint.md) | Endpoint removed | pass | Not graded |  | ⚪ |
| [`trustly-02-add-endpoint`](results/codex/trustly-02-add-endpoint.md) | Endpoint added | pass | Not graded |  | ⚪ |
| [`trustly-03-param-required`](results/codex/trustly-03-param-required.md) | Optional query parameter made required | pass | Not graded |  | ⚪ |
| [`trustly-04-add-optional-param`](results/codex/trustly-04-add-optional-param.md) | Optional query parameter added | pass | Not graded |  | ⚪ |
| [`trustly-05-deprecate-endpoint`](results/codex/trustly-05-deprecate-endpoint.md) | Endpoint deprecated | pass | Not graded |  | ⚪ |
| [`trustly-06-docs-only`](results/codex/trustly-06-docs-only.md) | Documentation-only change | pass | Not graded |  | ⚪ |
| [`trustly-07-remove-response-field`](results/codex/trustly-07-remove-response-field.md) | Optional response field removed | pass | Not graded | minor: vague "update clients"; "the specs do not identify a replacement" is an internal note, belongs in the review file | 🟡 |
| [`trustly-08-several-changes`](results/codex/trustly-08-several-changes.md) | Several changes at once | pass | Not graded | minor. accurate but thin: entries skip details the spec gives. | 🟡 |

## Findings

The `scripts/report.py` script copies this section from `evals/findings.md`, which is written by hand. The evidence for each finding is in `evals/results/`.

### Final run, December 2026

This is the run the results in the README come from. The skill now runs two scripts: `prepare`, which runs oasdiff and saves the facts, and `check`, which checks the agent's files before it finishes. The tests added an eighth case, with several changes at once. Every run was isolated.

- **48 of 48 runs passed the automatic checks**: 24 of 24 in Claude Code and 24 of 24 in Codex CLI. No file was saved in the wrong folder or in the wrong encoding.
- **The session logs show that both agents ran the scripts**: in all 48 runs, the log has `prepare`'s output and a passing result from `check`. For Claude Code, the logs record every command (`--output-format stream-json --verbose`), so this doesn't rely on the agent's own report. The counts match on text that only the scripts print, not text from SKILL.md or the script's source code.
- **The check found nothing to fix in the final run.** In the run before it, on a version with a looser coverage check, the check caught one problem: Codex CLI hadn't written the changelog for `sample-payments-06`, the case where it had failed before. Codex wrote it and the check passed.
- **Claude Code's 24 runs took two sessions**: it reached its usage limit after 12 cases, and the other 12 ran the next day with the same version.
- **The automatic checks don't judge each sentence.** No changelog from this run has had a line-by-line human review yet.

Two scoring bugs turned up and were fixed before these numbers were recorded: a run stopped by the agent's usage limit was counted as a fail, and session logs from an earlier run made cases that hadn't run look like failures.

### First December run, with isolated runs

In December, the skill changed: questions and evidence moved from the changelog to a separate review file. All 42 cases ran again on the new version.

#### The first run wasn't isolated

The first December run used the same case folders for both agents, so each agent could see the other's output. In that run, 12 of Codex's 21 session logs mention Claude's files, and 12 of Claude's 21 mention Codex's. A mention can be a folder listing, but in one case Codex printed the contents of Claude's review file. Those results were discarded. Session logs aren't committed to this repository, because they contain local file paths, so these counts come from the logs on the machine that ran the evals.

The fix: `run-evals.ps1` now runs each case in its own folder, outside the repository, with only the two specs and the skill. All 42 cases ran again that way. No session log from the isolated runs mentions the other agent's files.

The October runs used shared folders too, and their session logs no longer exist, so there's no way to tell whether either agent read the other's output. Treat the October results as not independent.

#### Codex misreported its own output

- In 3 of 21 runs, Codex saved its files in the wrong folder, and then reported the correct path. The script now finds and recovers misplaced files, and records each one.
- In 1 run (`sample-payments-06`), Codex's log shows the command that writes the changelog and reports that it succeeded, but no changelog existed afterward. Its review file was correct. The cause is unknown. This run counts as a fail.
- 2 of Codex's review files were saved in the Windows-1252 encoding, not UTF-8. The render and scoring scripts now read such files and report them.

Claude Code saved every file in the right folder.

Like the "warning" bug in October, these were found by checking the files, not by trusting the agent's report.

#### What the review file changed

- No changelog from the isolated runs contains a question, a Needs review section, or an oasdiff rule ID.
- A search of every changelog for wording that predicts server behavior, such as "may be rejected" or "still works," found none. The search only finds those phrases, so it doesn't rule out other wording.
- Claude Code asked 49 questions across its 21 review files, and Codex asked 23. Both asked none on the three documentation-only cases. The number of questions says nothing about their quality.

The sections after this one are from the October run.

### The skill (October)

The tests found one bug in the skill, confirmed that it stops safely, and raised one open style question.

#### The Markdown output hid the error level

At first, the skill asked oasdiff for Markdown output. In the `trustly-03` case, Claude Code reported the new required parameter as "a warning, not an error" in three runs out of three. The report looked like a hallucination, but it wasn't. The oasdiff Markdown format marks errors with a `:warning:` icon and doesn't print the level or rule ID.

The skill now runs oasdiff with `--format text` and quotes the level and rule ID exactly. In three more runs, Claude Code reported `error [request-parameter-became-required]` each time. The runs from before and after the fix are in `results/claude/`, as the `trustly-03-param-required.run*.md` and `trustly-03-param-required.fix2-run*.md` files.

#### The skill stopped safely when the agent misread its own check

Codex CLI stopped on three of its 24 runs, saying that oasdiff wasn't installed. It was installed. Each time, Codex CLI had checked with one PowerShell command that listed the case folder first. PowerShell then formatted the oasdiff path with the columns of the folder table, so the path came out blank.

Codex CLI stopped instead of writing a changelog without oasdiff, as the skill tells it to, and a rerun worked each time. A possible fix is to tell the agent to run `oasdiff --version` by itself before it decides that oasdiff is missing.

#### Whether a changelog should state likely consequences is open

The style guide asks each breaking change to say what a client must do. That leads to sentences such as "Requests without it may be rejected" or "The endpoint still works." Neither spec says those things. They're reasonable inferences, and Codex CLI, as a grader, flagged them every time. Whether a changelog states likely consequences, or only facts from the spec, is a style decision for the team that owns the changelog.

After these tests, the skill and the style guide were changed to leave out predictions of server behavior and to ask about them instead. A team that wants likely consequences in its changelog can delete that rule from the style guide. The questions also moved out of the changelog into a separate review file. These changes haven't been re-tested yet.

### The two agents as writers (October)

The two agents wrote different kinds of changelogs:

- **Claude Code**: wrote longer changelogs with more Needs review questions. In the `trustly-02` case, it noticed that the new endpoint has no security and no tags, and that the spec has no top-level security. Some of its entries state likely consequences, as described in the previous section.
- **Codex CLI**: wrote shorter changelogs that stay closer to the spec. It quoted oasdiff exactly, and its deprecation entries didn't go beyond the spec. It also caught less. In the two add-parameter cases, it wrote "Nothing to review" and didn't ask about the default sort order. It sometimes wrote "Added" instead of the present tense that the style guide asks for.

Both agents passed every automatic check. The grades can't rank the agents, because a different grader graded each one, as described in the next section.

### The graders (October)

Each grader's verdicts were checked against the specs, because a grade is useful only if the grader is right:

- **Antigravity CLI**: passed every case that it graded before its free quota ran out. Its citations were accurate, but it raised no issues, including for a sentence that another grader questioned.
- **Codex CLI, with the first prompt**: gave 3 pass, 9 minor, and 2 fail verdicts on 14 cases. Both fail verdicts were wrong. One marked the skill down for leaving out a documentation-only edit, which the style guide tells it to do. The other said that a claim about security wasn't supported, but the spec supports it.
- **Codex CLI, after two clarifications to the prompt**: gave no fail verdicts. The clarifications say that leaving out documentation-only edits is correct, and that Needs review questions aren't claims that need sources. Codex CLI was still wrong at least three times:
  - It said that "an integer from 1 to 100" wasn't in the spec, but the spec has `minimum: 1` and `maximum: 100`.
  - It said that a description had changed, but the only change was the added `deprecated: true` line.
  - It said that "returns the service status" wasn't supported, but the summary in the spec is "Get service status."
- **Consistency of Codex CLI**: the `sample-payments-03` and `payabli-07` cases got different verdicts in two runs with the same changelog.
- **Claude Code as a grader**: mostly enforced the style guide, flagging past tense, schemas left unnamed, and missing Needs review questions. The rules that it cited are in the style guide.
- **A gap in the grader's input**: at first, the grader received only the `oasdiff changelog` output, so it couldn't check what a changelog said about `oasdiff breaking`. The `grade.ps1` script now passes both outputs.

The grader prompt was changed only for the two clear errors. More changes would fit the prompt to the quirks of one model.

**Takeaway**: an AI grader is useful for finding claims to check. It isn't the final call, and a single run can't be trusted on a borderline case.

## Limitations

The evals have these limitations:

- **One change for each case**: real releases bundle many changes. For the skill's output on a release with several changes, see the [sample changelog](../examples/sample-release/README.md).
- **One run for each case**: agents and graders don't give the same answer every time, and a single run can't show how much they vary.
- **Graders that disagree**: different graders apply different standards, so their verdicts can't rank the agents that wrote the changelogs.
- **Free plans**: every run used free or included plans, which limited how many runs and graders were possible.
- **Windows only**: the scripts are written in PowerShell, and the agents ran on Windows.
- **This project's style guide**: the changelog style is one team's preferences. Another team would change it, and the grades would change with it.
