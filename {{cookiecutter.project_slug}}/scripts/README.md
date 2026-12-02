# scripts

The project's common jobs. Each script stops at the first step that fails, and lists the steps it didn't run.

- `setup.sh`: does the one-time GitHub settings in `SETUP.md` that it can, and ticks what's done.
- `github-app.sh`: creates or connects the GitHub App for template updates.
- `check.sh`: every check on all files, like CI.
- `ship.sh`: pushes main and waits for CI.
- `release.sh`: raises the version, pushes the tag and creates the GitHub release, which publishes to PyPI.
- `template-update.sh`: brings in the newest initi8 release through a pull request. With `--enable <option>`, turns on a template option the same way.
- `steps.sh`: the step runner the others use.
