#!/usr/bin/env bash
# shellcheck disable=SC2016  # steps are single-quoted on purpose: run_steps expands their variables when it runs them
# Does the one-time GitHub setup steps in SETUP.md that gh can do, checks the rest, and commits the ticked boxes.
# Run it once the repo is on GitHub. Run it again any time: it only changes what isn't done yet.
# Usage: scripts/setup.sh
set -uo pipefail
cd "$(git rev-parse --show-toplevel)" || exit 1
# shellcheck source=scripts/steps.sh
source scripts/steps.sh

run_steps \
  'gh auth status > /dev/null 2>&1 || { echo "Log in to GitHub first: gh auth login"; false; }' \
  'python3 .github/scripts/setup_checklist.py apply' \
  'git diff --quiet SETUP.md || git commit -q -m "chore: tick the setup steps that are done" SETUP.md' \
  'echo "FALSE and MANUAL steps are still open in SETUP.md: push to get an issue for each. NOT AVAILABLE ones are paid on a private repo: close their issues as not planned, unless you buy them."'
