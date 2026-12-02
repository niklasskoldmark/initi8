#!/usr/bin/env bash
# shellcheck disable=SC2016,SC2034  # steps are single-quoted on purpose: run_steps expands their variables when it runs them
# Updates the project to the newest initi8 release, and merges it through a pull request.
# Usage: scripts/template-update.sh
#   Makes the branch template-update, and runs cruft update. If a file didn't merge, it stops and lists the files.
# Usage: scripts/template-update.sh --continue
#   After you fixed those files: runs the checks, commits, pushes, opens the pull request, waits for CI and merges.
set -uo pipefail
cd "$(git rev-parse --show-toplevel)" || exit 1
# shellcheck source=scripts/steps.sh
source scripts/steps.sh

BRANCH="template-update"

# The newest v* tag of the template in .cruft.json. Sorted by number, so v0.10.0 comes after v0.9.0.
newest_release() {
  local template
  template=$(python3 -c 'import json; print(json.load(open(".cruft.json"))["template"])')
  git ls-remote --tags --refs "$template" "v*" | python3 -c '
import re, sys
tags = [line.split("refs/tags/")[1].strip() for line in sys.stdin if "refs/tags/" in line]
tags.sort(key=lambda tag: [int(part) for part in re.findall(r"\d+", tag)])
print(tags[-1] if tags else "")
'
}

# Files cruft couldn't merge: with conflict markers still in them, or as .rej files.
# git keeps marking a fixed file as unmerged until it's added, so this looks at the markers instead.
conflicts() {
  git diff --name-only --diff-filter=U | while IFS= read -r file; do
    if grep -q "^<<<<<<< \|^>>>>>>> " "$file"; then
      echo "$file"
    fi
  done
  git ls-files --others --exclude-standard "*.rej"
}

if [ "${1:-}" != "--continue" ]; then
  release=$(newest_release)
  if [ -z "$release" ]; then
    echo "The template has no releases yet." >&2
    exit 1
  fi
  if uv run --quiet cruft check --checkout "$release" > /dev/null 2>&1; then
    echo "The project is on the newest template release, $release. Nothing to do."
    exit 0
  fi
  run_steps \
    'test "$(git branch --show-current)" = main || { echo "Switch to main first."; false; }' \
    'test -z "$(git status --porcelain)" || { echo "Commit or stash these changes first:"; git status --short; false; }' \
    'git pull --ff-only' \
    'git switch -c "$BRANCH"' \
    'GIT_PAGER=cat uv run cruft update --checkout "$release" --skip-apply-ask' || exit 1
  if [ -n "$(conflicts)" ]; then
    echo
    echo "These files didn't merge. Fix them: keep the right lines, remove the conflict markers, apply or delete each .rej file."
    conflicts | sed 's/^/  /'
    echo
    echo "Then run: scripts/template-update.sh --continue"
    exit 1
  fi
fi

release=$(python3 -c 'import json; print(json.load(open(".cruft.json")).get("checkout") or "")')
run_steps \
  'test "$(git branch --show-current)" = "$BRANCH" || { echo "Run this on the branch $BRANCH."; false; }' \
  'test -z "$(conflicts)" || { echo "These files still need fixing:"; conflicts; false; }' \
  'git add -A' \
  'uv run pre-commit run --all-files || { git add -A && uv run pre-commit run --all-files; }' \
  'git add -A' \
  'git commit -m "chore: update from initi8 template${release:+ $release}"' \
  'git push -u origin "$BRANCH"' \
  'gh pr create --fill' \
  '.github/scripts/wait_for_ci.sh' \
  'gh pr merge --squash --delete-branch' \
  'git pull --ff-only'
