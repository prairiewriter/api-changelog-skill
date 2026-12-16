# How I worked with the agent

I built this skill with Claude as a collaborator, in chat and in Claude Code. The agent wrote a lot of the code and the first drafts. I set the goals, asked for criticism, checked its claims, and decided what shipped. This page shows real examples from those sessions. The prompts are quoted as I typed them.

## Ground rules I set

- **Ask for criticism, not approval.** Most of my prompts end with "No BS, no hallucinations, red team." I want the weak points first.
- **Verify before I believe it.** When the agent says a tool reported something, I run the tool myself.
- **Approve one step at a time.** In Claude Code, I approve each command. I don't use auto-approval for pushes or pull requests.
- **Say what's built and what isn't.** Anything designed but not built is labeled that way, in the repo and when I present it.

## Example 1: I asked whether the review process was clear

October 2026, while building the skill:

> Is it clear what the technical writer should do with the changelog? Are the expectations clear? Should we provide explicit instructions that the changelog must be reviewed by a technical writer and an engineering resource prior to publication. Finally, could the changelog be pushed automatically after a review cycle, or is that unnecessarily complicated? No BS, no hallucinations, red team.

What's in the repo now: the [Review requirements](workflow.md#review-requirements) section, which says who reviews what and when a changelog is ready to publish, and a pull request as the review cycle, with no extra publishing automation.

## Example 2: I checked a claim myself

October 2026, during the tests. In the `trustly-03` case, Claude Code's changelog said oasdiff rated a new required parameter as "a warning, not an error." The agent I was working with pointed out that this conflicted with the case check, which only passes when oasdiff reports an error. Instead of taking either word for it, I ran oasdiff myself:

```text
PS> .\tools\oasdiff.exe changelog evals\work\trustly-03-param-required\before.yaml evals\work\trustly-03-param-required\after.yaml
2 changes: 1 error, 0 warning, 1 info
error   [request-parameter-became-required] at evals\work\trustly-03-param-required\after.yaml
        in API POST /accounts/tokenize
                the 'query' request parameter 'verifyAccount' became required
```

It was an error, so the changelog was wrong. The first fix, a rule to quote oasdiff instead of paraphrasing it, didn't work: three more runs still said "warning." The cause was the input, not the model. oasdiff's Markdown output marks errors with a warning icon and doesn't print the level. Switching to the text output fixed it. For the details, see [the findings](../evals/findings.md).

## Example 3: I asked for a red team of my own presentation

December 2026, preparing to present this project. My brief started:

> Work with me honestly and briefly: no hallucinations, no invented details, no unsupported metrics. Red-team my work.

When I described the skill in more ambitious terms than the repo supports, the agent pushed back with evidence from the repo. Running the skill on pull requests was designed but not built. The changelog was a draft that still needed review. And the skill didn't yet ask whether a change should be announced. I kept the presentation to what the repo shows, and then built two of those gaps into the skill: the separate review file, and the question about whether to announce a change.

## Example 4: I corrected the agent

December 2026. The agent's first version of my presentation told the story from the developer's side: changelogs that miss breaking changes. That missed the point, so I corrected it:

> The skill is intended to inform technical writers (not developers) of changes in an OpenAPI spec.

The audience for the changelog is developers. The person the skill works for is the writer, who often isn't told what changed. The presentation and the README now start from that.

## Example 5: I asked the security question

December 2026. After weeks of work on the skill, its scripts, and two CI workflows that install oasdiff, I asked:

> Is oasdiff widely used? Are there any security concerns?

The agent hadn't raised security once. When it looked, it found three advisories published in 2026: two in the oasdiff command-line tool, where a spec could make oasdiff follow a `$ref` to a local file or an internal address even when told not to, and one in the oasdiff GitHub Action, which this repository doesn't use. Checking the repository against them showed three gaps. The skill accepted oasdiff versions that were affected. oasdiff follows external references by default, and the alert workflow ran it on pull requests. And CI installed oasdiff by piping a script from a branch.

I had the agent fix all three. The skill now requires oasdiff 1.35.0 or later, turns off external references unless a person says they trust both specs, and the workflows install a pinned release checked against its published checksum. I also added [AGENTS.md](../AGENTS.md), so any agent that changes this repository checks for advisories whenever it touches a tool, and raises security risks without being asked.
