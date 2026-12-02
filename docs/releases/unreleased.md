# Unreleased

## zizmor without the wait (R12)

- CI runs zizmor itself, and shows its findings as annotations on the run. A finding still fails the job. The job takes seconds instead of about three minutes, so `scripts/ship.sh` and `scripts/release.sh` are faster too. See [Workflow security](../../README.md#workflow-security).
- A new Code scanning workflow sends the findings to the Security tab on public repos: after a push to main that changes a workflow, and every Monday.
- initi8's own CI runs zizmor the same way, without the Security tab.

## Spelling in pre-commit and CI (R7)

- cspell now checks spelling in pre-commit and in a CI `spelling` job too, not only in VS Code. Same words list: `cspell.config.yaml`. See [Spell checking](../../README.md#spell-checking).
- `.github/cspell-cli.yaml` adds the Swedish dictionary for the command line, in projects with `en,sv`.

Existing projects: the update changes `ci.yml` and `.pre-commit-config.yaml`, and adds `code-scanning.yml` and `.github/cspell-cli.yaml`. Words your project uses but its `cspell.config.yaml` lacks now fail pre-commit and CI. `scripts/template-update.sh` stops at pre-commit and lists them. Add the real ones to `words:`, then run `scripts/template-update.sh --continue`.
