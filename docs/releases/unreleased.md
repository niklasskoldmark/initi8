# Unreleased

## Spelling skips the File sync list

- `.github/sync-files.toml` starts with `# cspell:disable`. Its paths hold other repos' names and media IDs, like `tccjzplr`, which cspell flagged as unknown words.

Existing projects: the update adds the line at the top of `.github/sync-files.toml`. Your entries are at the bottom, so it merges cleanly. If you added `.github/sync-files.toml` to `ignorePaths` in `cspell.config.yaml`, you can remove it.
