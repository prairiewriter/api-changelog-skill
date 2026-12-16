# Working on this repository

These instructions are for agents that change this repository: the skill, its scripts, the evals, the docs, and the workflows. They don't apply when you use the skill to draft a changelog. The evals run agents in a separate folder outside the repository, so they don't read this file.

## Review security when you touch a tool

This rule exists because a review of oasdiff in December 2026 found three security advisories that earlier work on this repository had missed. A person asked; no agent raised it. Before you add, upgrade, or change how the repository uses a tool, library, GitHub Action, or downloaded file:

1. **Check for advisories.** Look for security advisories for that tool, such as in the GitHub Advisory Database, NVD, or OSV, for the version you'll use. Say what you checked and what you found, even if you found nothing.
2. **Use a fixed version.** Require a version that has the fixes. If older versions are affected, raise the repository's minimum version and make the scripts refuse older ones.
3. **Pin it.** Use an exact release, an action's commit SHA with the version in a comment, and a checksum for any download. Don't pipe an install script from a branch.
4. **Treat input as untrusted.** Specs and pull-request content can come from anyone. Use safe defaults, such as `--allow-external-refs=false` for oasdiff, and make anything less safe an explicit option that a person chooses.
5. **Give workflows the least access they need.** Use `permissions: contents: read` and `persist-credentials: false`, and don't expose secrets to pull requests from forks.
6. **Raise risks without being asked.** If you notice a security risk or a weak default, say so first, with a recommendation, even when the task is about something else.

## Before you finish a change

- Run the tests: `python scripts/test_tool.py`, `python scripts/test_render.py`, `python scripts/test_score.py`, and `python scripts/test_review_packet.py`.
- Keep the docs in step: `README.md`, `docs/workflow.md` (including its Security section), and `evals/README.md`.
- Say what's built and tested, and what's only designed.
