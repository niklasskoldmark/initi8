# Unreleased

## Turning on an option

- `scripts/template-update.sh --enable <option>` turns on a template option in an existing project, as a pull request of its own. It stays on the project's current release, so the pull request holds only that option. Like `use_settings` or `use_devcontainer`. See [Turning on an option](../../README.md#turning-on-an-option).
- `--continue` works for both kinds of branch, `template-update` and `enable-<option>`, with a commit message to match.

Existing projects: the update changes `scripts/template-update.sh`, `scripts/README.md` and `CONTRIBUTING.md`.
