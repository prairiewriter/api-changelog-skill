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
