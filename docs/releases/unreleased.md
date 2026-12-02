# Unreleased

## Template updates leave the README alone

- New projects skip `README.md` on template updates, like `CHANGELOG.md`. The template writes the starting README, and after that it's the project's own. `scripts/new-project.sh` and the commands in the README pass `--skip README.md`. See [Create a new project](../../README.md#create-a-new-project).

Existing projects: add `"README.md"` to `"skip"` in `.cruft.json`, next to `"CHANGELOG.md"`. Then a template update never conflicts with your README again.
