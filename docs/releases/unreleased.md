# Unreleased

## Scripts for the common jobs

- Every project gets `scripts/`: `check.sh` runs every check, `ship.sh` pushes and waits for CI, `release.sh` releases, and `template-update.sh` brings in the newest initi8 release through a pull request. See [Checks in a generated project](../../README.md#checks-in-a-generated-project) and [By hand](../../README.md#by-hand).
- Each script stops at the first step that fails, and lists the steps it didn't run. `template-update.sh` stops when a file doesn't merge, and goes on with `--continue` once you fixed it.
- initi8 has `release.sh`, `ship.sh`, `check.sh`, and `new-project.sh`, which creates a project from the newest release and puts it on GitHub. See [Scripts for initi8](../../README.md#scripts-for-initi8).
- shellcheck checks every script, in pre-commit and CI.
- TODO: the issues that follow the repo get a design, a `meta` branch next to the code. The task runner moves to 4, since the scripts do the work.

Existing projects: the scripts arrive with this update. From the next release on, run `scripts/template-update.sh` instead of the commands by hand.
