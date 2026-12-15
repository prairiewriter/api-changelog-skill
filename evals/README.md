# Evals

The evals test the api-changelog skill on a set of cases. Each case is a pair of specs with one controlled change, and an answer key. The `scripts/make_cases.py` script makes the changes, so they aren't real releases of any API.

For the results, see the [eval report](REPORT.md).

## Cases

Each spec gets the following seven cases:

| Case | Change | Expected section |
|---|---|---|
| `01-remove-endpoint` | An endpoint is removed. | Breaking changes |
| `02-add-endpoint` | An endpoint is added. | New |
| `03-param-required` | An optional query parameter becomes required. | Breaking changes |
| `04-add-optional-param` | An optional query parameter is added. | New, not Breaking changes |
| `05-deprecate-endpoint` | An endpoint is marked as deprecated. | Deprecated |
| `06-docs-only` | Only a description changes. | No changes listed |
| `07-remove-response-field` | An optional response field is removed. | A judgment call |
| `08-several-changes` | Cases 01 to 05 and 07 at once, each on a different endpoint where possible. | Each change in its own section |

The cases run against every spec in `specs/`, plus `fixtures/sample-payments.yaml`. If a spec has no suitable target for a case, the script skips that case.

Case 07 is a judgment call on purpose. The oasdiff tool rates the removal of an optional response field as `info`, not breaking, but a client that reads the field still breaks. The automatic check passes if the entry isn't under New, so read the explanation in the changelog yourself.

## Before you begin

To run the evals, you need the following:

- Windows, with Windows PowerShell 5.1 and Python 3.
- Claude Code, Codex CLI, or both, signed in.

Run all commands from the root of the repository.

## Run the evals

To run the evals, complete the steps in the following sections.

### Set up the cases

To download oasdiff and the specs, build the cases in `evals/work/`, and install the skill there for each agent, run the setup script:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\setup.ps1
```

### Run everything with one command

To rebuild the cases, run both agents at the same time, score them, and build the review packets, run:

```powershell
.\scripts\run-all.ps1
```

It can take an hour, and you can leave it running. Each agent's progress goes to `results\AGENT\run.txt`. If an agent runs out of quota, it stops. After the quota resets, run `.\scripts\run-all.ps1 -Resume` to run only the cases that don't have a changelog yet.

The sections that follow run each step separately.

### Run the cases

The `run-evals.ps1` script runs each case in a new, non-interactive agent session. To run every case in Claude Code, run this command:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\run-evals.ps1 -Agent claude
```

To run the cases in Codex CLI, or only some cases, add parameters. For example, to run the Trustly cases in Codex CLI, run this command:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\run-evals.ps1 -Agent codex -Cases "trustly-*"
```

The `-Cases` parameter takes `*` and `?` wildcards, but not ranges such as `[67]`.

For each case, the script does the following:

1. Deletes the case's earlier changelog and review file, so that a failed run can't leave a stale result that looks like a pass.
2. Builds an isolated folder for the run, outside the repository, in your temporary folder. The folder holds only the case's two specs and a copy of the skill, so the agent can't see another agent's changelogs or the results of earlier runs.
3. Runs the agent there, and saves the session's output to `results/AGENT/CASE.log`. For Claude Code, the log records every step, as JSON lines (`--output-format stream-json --verbose`), so it shows each command the agent ran and its output. Codex CLI's log shows its commands too.
4. Copies the changelog and the review file back to the case's folder. If the agent saved them in the wrong folder, the script recovers them and records that in the log. If the agent wrote no changelog, the script keeps the isolated folder so that you can see what happened.

After the last case, the script runs the scorer.

Codex CLI runs in its `workspace-write` sandbox, so it can write only inside the isolated folder. If an agent runs out of quota, the script stops. Run the remaining cases later. Claude Code and Codex CLI have separate quotas, and each run is isolated, so you can run both agents at the same time, in two terminals.

The scorer counts a run as FAIL when the agent ran but wrote no changelog, and as "not run" only when there's no log. It also checks the review file's format, and notes files that were saved in the wrong folder or that aren't UTF-8. It runs the skill's own coverage check too: a change that oasdiff found but neither file mentions is a FAIL. That check needs oasdiff on the PATH.

### Review a sample by hand

The automatic checks don't judge whether each sentence is right. Review a sample of cases yourself. To build a review packet for each case in the default sample of 6, run:

```powershell
python scripts\review_packet.py
```

The default sample has one case of each kind, from both agents and all three specs, and two several-changes cases. To review other cases, name them, such as `python scripts\review_packet.py claude:trustly-05-deprecate-endpoint`.

Each packet, in `evals\review\`, reads from top to bottom:

1. Three questions to answer: is every change in the changelog, is each in the right section, and does any sentence say something the specs don't? Then a Verdict line.
2. What the scripts already checked, so you don't check it again: coverage, leaks, the review file's format, names in code format, and whether the review file's evidence matches oasdiff.
3. The sentences to check: the lines that make a claim a spec rarely states.
4. Each change that oasdiff found, followed by only the changelog entries about it.
5. Any changelog entry that matches no change, which may be invented.
6. The full changelog, review file, oasdiff output, and spec diff, folded away for reference.

Write your verdict on the packet's Verdict line, starting with pass, minor, or fail, such as `Verdict: minor: says requests "may be rejected"`. Then, to copy every verdict into the Writer review column of `results\AGENT\scores.md`, run:

```powershell
python scripts\review_packet.py --collect
```

Then build the report again. The script doesn't rebuild a packet that already has a verdict, so your work isn't overwritten. The packets contain lines from the specs, so they aren't committed.

The first packets put a long spec diff above the changelog, with a six-item checklist, and reviewing them meant scrolling back and forth and guessing. The current layout came from that attempt.

### Grade the changelogs

To have a different agent grade each changelog, run `grade.ps1`. For example, to have Codex CLI grade the changelogs that Claude Code wrote, run this command:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\grade.ps1 -Agent claude -Grader codex
```

The `-Agent` parameter is the agent that wrote the changelogs, and `-Grader` is the agent that grades them. Use a different agent for each, so that no agent grades its own work.

The script runs oasdiff itself and includes the output in the [grader prompt](grader-prompt.md), so the grader doesn't need permission to run commands. Codex CLI grades in its `read-only` sandbox.

Each grade is saved in `results/AGENT/grades/`, and its verdict (pass, minor, or fail) appears in the Auto review column of `results/AGENT/scores.md`. A run that doesn't return a verdict doesn't replace an earlier grade.

### Build the report

To build `evals/REPORT.md` from the results, run the report script:

```powershell
python .\scripts\report.py
```

The report includes `evals/findings.md`, which is written by hand. To change the findings, edit that file and build the report again.

## Run the cases in Antigravity CLI

The `run-evals.ps1` script doesn't support Antigravity CLI, because Antigravity CLI denies tool use in non-interactive mode. To run the cases in Antigravity CLI, do the following:

1. In a new terminal, go to `evals\work`, and start `agy`.
2. To confirm that the skill is installed, ask `What skills do you have?`. The list includes `api-changelog`.
3. For each case, start a new session and give it this prompt:

   ```text
   Use the api-changelog skill. Write a changelog comparing CASE/before.yaml (base) to CASE/after.yaml (revision). Save it as CASE/changelog-antigravity.md. Work only from the files in that folder.
   ```

   Replace `CASE` with the name of the case folder, such as `trustly-01-remove-endpoint`.

4. From the root of the repository, run `python scripts/score.py antigravity`.

To use Antigravity CLI as a grader, first allow the `read_file(*)` rule in its project permissions.

## Add a writer review

Graders can be wrong. To record your own verdict on a changelog, use a review packet and `--collect`, or edit the Writer review column in `results/AGENT/scores.md`. Start the review with pass, minor, or fail, such as `minor: past tense in the entry`. The report uses your verdict instead of the graders' verdicts. The scorer keeps your reviews when you run it again.

A writer review covers whether the changelog matches the specs: the right change, in the right section, worded as the style guide asks, with nothing invented. It doesn't settle how the API behaves or whether the spec is right. Those questions belong to the engineers who own the spec. The skill lists them in the review file next to each changelog. (In the results from the tested version, they're in the changelog's Needs review section.)

## Keep the answer keys out of reach

The answer keys are in `evals/answers/`, outside the agent's working folder. If an agent asks to read files outside `evals/work/`, deny the request.
