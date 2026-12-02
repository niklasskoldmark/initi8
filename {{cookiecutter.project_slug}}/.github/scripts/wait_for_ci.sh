#!/usr/bin/env bash
# Waits for a workflow run on the commit you are on, and fails if the run fails.
# Usage: .github/scripts/wait_for_ci.sh [workflow file], like ci.yml (the default) or release.yml.
# It looks for the run of this exact commit, so an older run can never be mistaken for it.
# gh's own --commit filter finds nothing for some runs, so this compares each run's commit itself.
set -euo pipefail

workflow="${1:-ci.yml}"
commit=$(git rev-parse HEAD)
echo "Waiting for the $workflow run of ${commit:0:7}: $(git log -1 --format=%s)"
run=""
for attempt in $(seq 1 60); do
  if ! found=$(gh run list --workflow "$workflow" --limit 20 --json databaseId,headSha --jq "[.[] | select(.headSha == \"$commit\")][0].databaseId // empty" 2>&1); then
    echo "gh run list failed: $found" >&2
    exit 1
  fi
  run="$found"
  if [ -n "$run" ]; then
    break
  fi
  echo "  attempt $attempt of 60: GitHub hasn't started the run yet. Checking again in 2 seconds."
  sleep 2
done
if [ -z "$run" ]; then
  echo "No $workflow run for ${commit:0:7} after 2 minutes. Was the commit pushed, and does the workflow run on this branch?" >&2
  exit 1
fi
echo "Found run $run: $(gh run view "$run" --json url --jq .url)"
gh run watch "$run" --exit-status --compact
