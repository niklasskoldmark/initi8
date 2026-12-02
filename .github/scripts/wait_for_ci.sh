#!/usr/bin/env bash
# Waits for a workflow run on the commit you are on, and fails if the run fails.
# Usage: .github/scripts/wait_for_ci.sh [workflow file], like ci.yml (the default) or release.yml.
# It looks for the run of this exact commit, so an older run can never be mistaken for it.
set -euo pipefail

workflow="${1:-ci.yml}"
commit=$(git rev-parse HEAD)
run=""
for _ in $(seq 1 60); do
  run=$(gh run list --workflow "$workflow" --commit "$commit" --limit 1 --json databaseId --jq '.[0].databaseId // empty')
  if [ -n "$run" ]; then
    break
  fi
  sleep 2
done
if [ -z "$run" ]; then
  echo "No $workflow run for ${commit:0:7} after 2 minutes. Was it pushed?" >&2
  exit 1
fi
gh run watch "$run" --exit-status --compact
