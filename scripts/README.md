# scripts

initi8's own jobs. Each script stops at the first step that fails, and lists the steps it didn't run.

- `check.sh`: every check on all files, like CI. Also in the template.
- `ship.sh`: pushes main and waits for CI. Also in the template.
- `release.sh`: releases initi8. Needs notes in `docs/releases/unreleased.md`.
- `new-project.sh`: creates a project from the newest release and puts it on GitHub.
- `steps.sh`: the step runner the others use. Also in the template.
