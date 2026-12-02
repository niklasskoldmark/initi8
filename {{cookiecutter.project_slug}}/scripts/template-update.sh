#!/usr/bin/env bash
# shellcheck disable=SC2016,SC2034  # steps are single-quoted on purpose: run_steps expands their variables when it runs them
# Brings changes from the initi8 template into the project, through a pull request.
# Usage: scripts/template-update.sh
#   Updates to the newest initi8 release on the branch template-update.
# Usage: scripts/template-update.sh --enable <option>
#   Turns on one of the template's options, like use_settings, on the branch enable-<option>. Stays on the project's current release.
# Usage: scripts/template-update.sh --continue
#   After you fixed the files that didn't merge: runs the checks, commits, pushes, opens the pull request, waits for CI and merges.
# If a file doesn't merge, the first two stop and list it. Fix it, then run --continue.
# Files the project skips on updates, like AGENTS.md, only get their marked blocks updated, by .github/scripts/template_blocks.py.
set -uo pipefail
cd "$(git rev-parse --show-toplevel)" || exit 1
# shellcheck source=scripts/steps.sh
source scripts/steps.sh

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

# The release the project is on now, from .cruft.json.
current_release() {
  python3 -c 'import json; data = json.load(open(".cruft.json")); print(data.get("checkout") or data["commit"])'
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

# Stops with the list of files to fix, if cruft couldn't merge some of them.
stop_on_conflicts() {
  if [ -n "$(conflicts)" ]; then
    echo
    echo "These files didn't merge. Fix them: keep the right lines, remove the conflict markers, apply or delete each .rej file."
    conflicts | sed 's/^/  /'
    echo
    echo "Then run: scripts/template-update.sh --continue"
    exit 1
  fi
}

case "${1:-}" in
  --continue)
    ;;
  --enable)
    option="${2:-}"
    if [ -z "$option" ]; then
      echo "Usage: scripts/template-update.sh --enable <option>, like use_settings" >&2
      exit 2
    fi
    BRANCH="enable-$option"
    release=$(current_release)
    run_steps \
      'test "$(git branch --show-current)" = main || { echo "Switch to main first."; false; }' \
      'test -z "$(git status --porcelain)" || { echo "Commit or stash these changes first:"; git status --short; false; }' \
      'git pull --ff-only' \
      'git switch -c "$BRANCH"' \
      'GIT_PAGER=cat uv run cruft update --checkout "$release" --skip-apply-ask --variables-to-update "{\"$option\": \"true\"}"' \
      'uv run python .github/scripts/template_blocks.py --checkout "$release"' \
      'test -n "$(git status --porcelain)" || { echo "Nothing changed. Is $option an option of initi8 $release, and is it off now?"; git switch -q main; git branch -q -D "$BRANCH"; false; }' || exit 1
    stop_on_conflicts
    ;;
  "")
    BRANCH="template-update"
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
      'GIT_PAGER=cat uv run cruft update --checkout "$release" --skip-apply-ask' \
      'uv run python .github/scripts/template_blocks.py --checkout "$release"' || exit 1
    stop_on_conflicts
    ;;
  *)
    echo "Usage: scripts/template-update.sh [--enable <option> | --continue]" >&2
    exit 2
    ;;
esac

# The branch says which kind of change this is, so --continue works for both.
BRANCH=$(git branch --show-current)
release=$(current_release)
case "$BRANCH" in
  template-update) message="chore: update from initi8 template $release" ;;
  enable-*) message="feat: turn on ${BRANCH#enable-} from the initi8 template" ;;
  *)
    echo "Run this on a branch made by this script: template-update or enable-<option>." >&2
    exit 1
    ;;
esac
run_steps \
  'test -z "$(conflicts)" || { echo "These files still need fixing:"; conflicts; false; }' \
  'git add -A' \
  'uv run pre-commit run --all-files || { git add -A && uv run pre-commit run --all-files; }' \
  'git add -A' \
  'git commit -m "$message"' \
  'git push -u origin "$BRANCH"' \
  'gh pr create --fill' \
  '.github/scripts/wait_for_ci.sh' \
  'gh pr merge --squash --delete-branch' \
  'git pull --ff-only'
