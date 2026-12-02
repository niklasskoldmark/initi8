# Unreleased

## Release notes in the repo, and on GitHub's Releases page

- The notes for each release live in `docs/releases/`, one file per release, so they travel with the repo. GitHub's Releases aren't part of git, but tags are.
- Write the notes for the next release in `docs/releases/unreleased.md` while you work. `bump-my-version` renames it to the new version, and won't release without it. See [Releasing initi8](../../README.md#releasing-initi8).
- A new Release workflow creates the GitHub Release when a tag is pushed: the release's notes, then every commit, sorted by git-cliff.
- What's new in the README shows the notes so far and the three newest releases. Older ones are in `docs/releases/`, and changes from before releases existed are in `before-v0.19.0.md`.
- The Template update pull request and issue link to the release's page.

## TODO: boundaries for coding agents

- The optional dev container moves up to priority 2. Inside it, an agent only sees the project.
- New TODO row: a guide and a macOS script for a separate agent user, with shared and private folders like between people who share a computer.

## TODO: `.aiignore` and secrets outside the project

- The TODO row for assistant ignore files now has a design: `.aiignore` as the source, each tool's file generated from it with a section of its own that's kept, and Claude Code's deny rules merged into its settings.
- New TODO row: secrets outside the project folder. Ignore files and instructions don't stop an assistant that runs commands. Out of the folder is the only reliable place.

## TODO: coding assistants, document mirroring, effort 1 to 5

- Effort uses 1 to 5, like priority. 1 is about an hour, 5 a month or more.
- New TODO rows: `gh` commands for releases and pull requests, a project description for people and coding assistants, ignore rules and an agent workflow for the assistants, and mirroring of external documents.
