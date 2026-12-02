# Unreleased

## Documentation-only changes skip the slow checks

- CI's first job sorts the changed files into documentation, workflows and code. A change to `docs/` or top-level Markdown files skips the tests and the package check. zizmor only runs when a workflow changed. See [Checks in a generated project](../../README.md#checks-in-a-generated-project).
- The pytest pre-commit hook skips commits that only change documentation.
- initi8's own CI does the same: a README edit takes about half a minute instead of three.
- If a project's tests read a top-level Markdown file, move its pattern to code, in the `changes` job and the pytest hook.
- TODO: accepted issues that follow the repo, and zizmor without the Security tab wait.

Existing projects: nothing to do.
