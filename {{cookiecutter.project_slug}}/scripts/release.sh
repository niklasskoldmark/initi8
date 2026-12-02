#!/usr/bin/env bash
# shellcheck disable=SC2016,SC2034  # steps are single-quoted on purpose: run_steps expands their variables when it runs them
# Releases the project: waits for CI on main, bumps the version, pushes the tag and creates the GitHub release.
# The GitHub release starts the Publish workflow, which uploads to PyPI.
# Usage: scripts/release.sh [patch|minor|major]. The default is patch.
set -uo pipefail
cd "$(git rev-parse --show-toplevel)" || exit 1
# shellcheck source=scripts/steps.sh
source scripts/steps.sh

part="${1:-patch}"
case "$part" in
  patch | minor | major) ;;
  *) echo "Usage: scripts/release.sh [patch|minor|major]" >&2; exit 2 ;;
esac

run_steps \
  'test "$(git branch --show-current)" = main || { echo "Switch to main first."; false; }' \
  'test -z "$(git status --porcelain)" || { echo "Commit or stash these changes first:"; git status --short; false; }' \
  'git pull --ff-only' \
  'git push' \
  '.github/scripts/wait_for_ci.sh' \
  'git pull --ff-only' \
  "uv run bump-my-version bump $part" \
  'git push --follow-tags' \
  'tag=$(git describe --tags --abbrev=0) && gh release create "$tag" --generate-notes --verify-tag' \
  'echo "Released $tag. Follow the upload to PyPI with: gh run list --workflow publish.yml"'
