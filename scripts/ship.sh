#!/usr/bin/env bash
# shellcheck disable=SC2016,SC2034  # steps are single-quoted on purpose: run_steps expands their variables when it runs them
# Pushes main and waits for CI on the pushed commit. Fails if CI fails.
# Usage: scripts/ship.sh
set -uo pipefail
cd "$(git rev-parse --show-toplevel)" || exit 1
# shellcheck source=scripts/steps.sh
source scripts/steps.sh

run_steps \
  'test "$(git branch --show-current)" = main || { echo "Switch to main first."; false; }' \
  'test -z "$(git status --porcelain)" || { echo "Commit or stash these changes first:"; git status --short; false; }' \
  'git pull --ff-only' \
  'git push' \
  '.github/scripts/wait_for_ci.sh'
