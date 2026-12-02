# Unreleased

## Release fixes

- A Release made by hand for an older tag no longer takes the Latest mark. Only the newest tag gets it.
- `.github/scripts/wait_for_ci.sh` waits for the workflow run of the commit you are on, instead of guessing with `sleep`. It says what it's waiting for, shows each attempt, and prints the run's link once found. The release command in [Releasing initi8](../../README.md#releasing-initi8) uses it.
