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
# GitHub usually starts a run within seconds. When Actions is busy, it can take minutes.
for attempt in $(seq 1 150); do
  if ! found=$(gh run list --workflow "$workflow" --limit 20 --json databaseId,headSha,url --jq "[.[] | select(.headSha == \"$commit\")][0] | select(.) | \"\\(.databaseId) \\(.url)\"" 2>&1); then
    echo "gh run list failed: $found" >&2
    exit 1
  fi
  run="$found"
  if [ -n "$run" ]; then
    break
  fi
  if [ $((attempt % 15)) -eq 1 ]; then
    echo "  GitHub hasn't started the run yet. Waited $(((attempt - 1) * 2)) of 300 seconds. Checking every 2 seconds."
  fi
  sleep 2
done
if [ -z "$run" ]; then
  echo "No $workflow run for ${commit:0:7} after 5 minutes. Check https://www.githubstatus.com, and the Actions tab." >&2
  echo "If it never started, start it by hand. For release.yml: gh workflow run release.yml -f tag=<the tag>" >&2
  exit 1
fi
# The URL comes from the same list. Asking for it separately can fail for a run GitHub has only just created.
url="${run#* }"
run="${run%% *}"
echo "Found run $run: $url"
gh run watch "$run" --exit-status --compact
