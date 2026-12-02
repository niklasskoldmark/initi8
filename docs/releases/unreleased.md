# Unreleased

## zizmor without the wait (R12)

- CI runs zizmor itself, and shows its findings as annotations on the run. A finding still fails the job. The job takes seconds instead of about three minutes, so `scripts/ship.sh` and `scripts/release.sh` are faster too. See [Workflow security](../../README.md#workflow-security).
- A new Code scanning workflow sends the findings to the Security tab on public repos: after a push to main that changes a workflow, and every Monday.
- initi8's own CI runs zizmor the same way, without the Security tab.

## Spelling in pre-commit and CI (R7)

- cspell now checks spelling in pre-commit and in a CI `spelling` job too, not only in VS Code. Same words list: `cspell.config.yaml`. See [Spell checking](../../README.md#spell-checking).
- `.github/cspell-cli.yaml` adds the Swedish dictionary for the command line, in projects with `en,sv`.

## CodeQL, and steps that cost money (R6)

- `SETUP.md` gets a step for CodeQL code scanning. `scripts/setup.sh` turns on GitHub's default setup where the plan allows it. See [Setup checklist](../../README.md#setup-checklist).
- On a private repo, push protection and CodeQL show NOT AVAILABLE instead of FALSE: GitHub only offers them for free on public repos.

## The GitHub App in a few clicks (R2)

- `scripts/github-app.sh` creates the GitHub App for template updates from a manifest: it opens GitHub's page with the name and permissions filled in, and you click Create. It stores the client ID and the key in the repo, and opens the page to install the App. See [Automatically, every week](../../README.md#automatically-every-week).
- It keeps the App's key in `~/.config/initi8/github-app/`, readable only by you, so the next project reuses the same App. The key is never printed, and goes to `gh` through its input, never on the command line.

Existing projects: the update changes `ci.yml` and `.pre-commit-config.yaml`, and adds `code-scanning.yml` and `.github/cspell-cli.yaml`. Words your project uses but its `cspell.config.yaml` lacks now fail pre-commit and CI. `scripts/template-update.sh` stops at pre-commit and lists them. Add the real ones to `words:`, then run `scripts/template-update.sh --continue`. `SETUP.md` is the project's own, so a project that has one gets the CodeQL step only if you add this line under Security:
`- [ ] **CodeQL code scanning** (setup:codeql): GitHub analyzes the code for security bugs on every push and pull request. Free for public repos.`
Then run `scripts/github-app.sh` once per project, to replace the "template updates" step's issue with automatic pull requests.
