# Unreleased

## Template updates leave the README alone

- New projects skip `README.md` on template updates, like `CHANGELOG.md`. The template writes the starting README, and after that it's the project's own. `scripts/new-project.sh` and the commands in the README pass `--skip README.md`. See [Create a new project](../../README.md#create-a-new-project).

## CONTRIBUTING.md

- What the template keeps up to date moved from a project's README to a new `CONTRIBUTING.md`: setup, the scripts, commit messages, the conventions, configuration and coding assistants. GitHub links it from the repo page, and from new issues and pull requests. See [Project layout](../../README.md#project-layout).
- A new project's README is short: install, usage, and a link to `CONTRIBUTING.md`.

## Fixes

- `scripts/template-update.sh --continue` no longer stops at a file you already fixed. It looked at git's "unmerged" mark, which stays until the file is added. It now looks for conflict markers left in the file.

## Architecture

- A decision and a lesson learned in `ARCHITECTURE.md`: the template owns whole files, never text a project rewrote. sweidentipy's first update in a while hit a README conflict, which led to the two changes above.

Existing projects: the update adds `CONTRIBUTING.md`, and changes `AGENTS.md`. Add `"README.md"` to `"skip"` in `.cruft.json`, next to `"CHANGELOG.md"`. Then a template update never conflicts with your README again. The scripts table and Conventions in your README can then go, since `CONTRIBUTING.md` has them.
