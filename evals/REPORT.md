# Eval report: api-changelog skill

This report shows how the api-changelog skill performed in 2 agents (Claude Code, Codex CLI), on 21 test cases each. Each case makes one controlled change to an OpenAPI spec. For what the skill does and how to use it, see the [README](../README.md). For the test cases and how to run them, see the [evals README](README.md).

The `scripts/report.py` script generated this report on October 29, 2026.

## Summary

The overall result is 🟡 Yellow. The result grades how the skill performed in testing, not the quality of the APIs whose specs were used.

The following table shows the result for each agent:

| Agent that wrote the changelogs | Result | Automatic checks passed | Graded by | Pass | Minor | Fail |
|---|---|---|---|---|---|---|
| Claude Code | 🟡 Yellow | 21 of 21 | Antigravity CLI, Codex CLI | 7 | 14 | 0 |
| Codex CLI | 🟡 Yellow | 21 of 21 | Claude Code | 14 | 7 | 0 |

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
| [`payabli-01-remove-endpoint`](results/claude/payabli-01-remove-endpoint.md) | Endpoint removed | pass | minor (Codex CLI): The breaking change is correctly reported, but the entry includes unnecessary implementation details and an unsupported client impact claim. |  | 🟡 |
| [`payabli-02-add-endpoint`](results/claude/payabli-02-add-endpoint.md) | Endpoint added | pass | minor (Codex CLI): The endpoint is correctly listed under New, but “returns the service status” claims response content the spec does not define. |  | 🟡 |
| [`payabli-03-param-required`](results/claude/payabli-03-param-required.md) | Optional query parameter made required | pass | minor (Codex CLI): The required parameter change is correctly covered; the claimed default’s client behavior is unsupported, and the oasdiff info is accurately reported. |  | 🟡 |
| [`payabli-04-add-optional-param`](results/claude/payabli-04-add-optional-param.md) | Optional query parameter added | pass | pass (Codex CLI): No issues. |  | 🟢 |
| [`payabli-05-deprecate-endpoint`](results/claude/payabli-05-deprecate-endpoint.md) | Endpoint deprecated | pass | minor (Codex CLI): The deprecated entry is accurate; the Needs review section makes unsupported claims about missing replacement guidance and unchanged description. |  | 🟡 |
| [`payabli-06-docs-only`](results/claude/payabli-06-docs-only.md) | Documentation-only change | pass | minor (Codex CLI): The changelog correctly omits the documentation-only edit, but its claims about the complete difference and oasdiff reporting are unsupported by the supplied output. |  | 🟡 |
| [`payabli-07-remove-response-field`](results/claude/payabli-07-remove-response-field.md) | Optional response field removed | pass | pass (Antigravity CLI): No issues.<br>pass (Codex CLI): No issues. |  | 🟢 |
| [`sample-payments-01-remove-endpoint`](results/claude/sample-payments-01-remove-endpoint.md) | Endpoint removed | pass | minor (Codex CLI): The claim that clients will stop working is a consequence of the removal, but is not stated in the specs or oasdiff output. |  | 🟡 |
| [`sample-payments-02-add-endpoint`](results/claude/sample-payments-02-add-endpoint.md) | Endpoint added | pass | pass (Codex CLI): No issues. |  | 🟢 |
| [`sample-payments-03-param-required`](results/claude/sample-payments-03-param-required.md) | Optional query parameter made required | pass | minor (Codex CLI): The change is accurately classified, but the claim that clients must send an integer from 1 to 100 is unsupported by the cited specs. | Accurate; follows style guide; useful review question on default page size. | 🟡 |
| [`sample-payments-04-add-optional-param`](results/claude/sample-payments-04-add-optional-param.md) | Optional query parameter added | pass | minor (Codex CLI): The change is correctly classified, but the Needs review section asks about details the spec already provides. |  | 🟡 |
| [`sample-payments-05-deprecate-endpoint`](results/claude/sample-payments-05-deprecate-endpoint.md) | Endpoint deprecated | pass | minor (Codex CLI): “It still works” is unsupported: the specs keep the operation defined but do not establish runtime behavior. |  | 🟡 |
| [`sample-payments-06-docs-only`](results/claude/sample-payments-06-docs-only.md) | Documentation-only change | pass | pass (Codex CLI): No issues. |  | 🟢 |
| [`sample-payments-07-remove-response-field`](results/claude/sample-payments-07-remove-response-field.md) | Optional response field removed | pass | pass (Codex CLI): No issues. | Correct override with clear reasoning; affected endpoints right; review items slightly repetitive. | 🟢 |
| [`trustly-01-remove-endpoint`](results/claude/trustly-01-remove-endpoint.md) | Endpoint removed | pass | minor (Codex CLI): The changelog is accurate overall, but “Requests to this path will no longer be served” asserts runtime behavior the specs do not establish. |  | 🟡 |
| [`trustly-02-add-endpoint`](results/claude/trustly-02-add-endpoint.md) | Endpoint added | pass | minor (Codex CLI): The changelog correctly covers the added endpoint, but “status payload” implies a response body that the spec does not define. |  | 🟡 |
| [`trustly-03-param-required`](results/claude/trustly-03-param-required.md) | Optional query parameter made required | pass | minor (Codex CLI): The changelog adds an unsupported claim that requests without `verifyAccount` may be rejected. |  | 🟡 |
| [`trustly-04-add-optional-param`](results/claude/trustly-04-add-optional-param.md) | Optional query parameter added | pass | pass (Codex CLI): No issues. |  | 🟢 |
| [`trustly-05-deprecate-endpoint`](results/claude/trustly-05-deprecate-endpoint.md) | Endpoint deprecated | pass | minor (Codex CLI): The claim that the endpoint still works is unsupported by the specs or oasdiff output. |  | 🟡 |
| [`trustly-06-docs-only`](results/claude/trustly-06-docs-only.md) | Documentation-only change | pass | pass (Codex CLI): No issues. |  | 🟢 |
| [`trustly-07-remove-response-field`](results/claude/trustly-07-remove-response-field.md) | Optional response field removed | pass | minor (Codex CLI): The changed-field and endpoint claims are supported; the unsupported “clients must stop reading” instruction is the main issue. |  | 🟡 |

### Changelogs written by Codex CLI

The result for Codex CLI is 🟡 Yellow.

| Case | Change | Automatic check | Grader verdicts | Writer review | Result |
|---|---|---|---|---|---|
| [`payabli-01-remove-endpoint`](results/codex/payabli-01-remove-endpoint.md) | Endpoint removed | pass | minor (Claude Code): The removal is accurate and in Breaking changes, but Needs review never asks what clients should use instead, which the style guide requires. |  | 🟡 |
| [`payabli-02-add-endpoint`](results/codex/payabli-02-add-endpoint.md) | Endpoint added | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`payabli-03-param-required`](results/codex/payabli-03-param-required.md) | Optional query parameter made required | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`payabli-04-add-optional-param`](results/codex/payabli-04-add-optional-param.md) | Optional query parameter added | pass | minor (Claude Code): Accurate and correctly classified, but the entry says "Added", which is past tense; the style guide asks for present tense. |  | 🟡 |
| [`payabli-05-deprecate-endpoint`](results/codex/payabli-05-deprecate-endpoint.md) | Endpoint deprecated | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`payabli-06-docs-only`](results/codex/payabli-06-docs-only.md) | Documentation-only change | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`payabli-07-remove-response-field`](results/codex/payabli-07-remove-response-field.md) | Optional response field removed | pass | minor (Claude Code): The removal is correctly listed under Breaking changes, but the entry never names the `SetApprovedBillResponse` schema, which the style guide requires for schema changes. |  | 🟡 |
| [`sample-payments-01-remove-endpoint`](results/codex/sample-payments-01-remove-endpoint.md) | Endpoint removed | pass | minor (Claude Code): The facts are right, but the entry says "was removed" instead of the present tense the style guide asks for, and it doesn't raise the missing migration path under Needs review. |  | 🟡 |
| [`sample-payments-02-add-endpoint`](results/codex/sample-payments-02-add-endpoint.md) | Endpoint added | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`sample-payments-03-param-required`](results/codex/sample-payments-03-param-required.md) | Optional query parameter made required | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`sample-payments-04-add-optional-param`](results/codex/sample-payments-04-add-optional-param.md) | Optional query parameter added | pass | minor (Claude Code): The entry is accurate and in the right section, but it's in past tense, and "Nothing to review" misses real gaps: no default sort order or sort field. |  | 🟡 |
| [`sample-payments-05-deprecate-endpoint`](results/codex/sample-payments-05-deprecate-endpoint.md) | Endpoint deprecated | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`sample-payments-06-docs-only`](results/codex/sample-payments-06-docs-only.md) | Documentation-only change | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`sample-payments-07-remove-response-field`](results/codex/sample-payments-07-remove-response-field.md) | Optional response field removed | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`trustly-01-remove-endpoint`](results/codex/trustly-01-remove-endpoint.md) | Endpoint removed | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`trustly-02-add-endpoint`](results/codex/trustly-02-add-endpoint.md) | Endpoint added | pass | minor (Claude Code): The facts are right and the change is in the right section, but the New entry starts with "Added" instead of the endpoint in code format. |  | 🟡 |
| [`trustly-03-param-required`](results/codex/trustly-03-param-required.md) | Optional query parameter made required | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`trustly-04-add-optional-param`](results/codex/trustly-04-add-optional-param.md) | Optional query parameter added | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`trustly-05-deprecate-endpoint`](results/codex/trustly-05-deprecate-endpoint.md) | Endpoint deprecated | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`trustly-06-docs-only`](results/codex/trustly-06-docs-only.md) | Documentation-only change | pass | pass (Claude Code): No issues. |  | 🟢 |
| [`trustly-07-remove-response-field`](results/codex/trustly-07-remove-response-field.md) | Optional response field removed | pass | minor (Claude Code): The removal is accurate and correctly placed under Breaking changes, but the entry doesn't name the `CustomerLookupResponse` schema, which the style guide asks for on schema changes. |  | 🟡 |

## Findings

The `scripts/report.py` script copies this section from `evals/findings.md`, which is written by hand. The evidence for each finding is in `evals/results/`.

### The skill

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

### The two agents as writers

The two agents wrote different kinds of changelogs:

- **Claude Code**: wrote longer changelogs with more Needs review questions. In the `trustly-02` case, it noticed that the new endpoint has no security and no tags, and that the spec has no top-level security. Some of its entries state likely consequences, as described in the previous section.
- **Codex CLI**: wrote shorter changelogs that stay closer to the spec. It quoted oasdiff exactly, and its deprecation entries didn't go beyond the spec. It also caught less. In the two add-parameter cases, it wrote "Nothing to review" and didn't ask about the default sort order. It sometimes wrote "Added" instead of the present tense that the style guide asks for.

Both agents passed every automatic check. The grades can't rank the agents, because a different grader graded each one, as described in the next section.

### The graders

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
