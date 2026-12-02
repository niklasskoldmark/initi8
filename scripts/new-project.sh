#!/usr/bin/env bash
# shellcheck disable=SC2016,SC2034  # steps are single-quoted on purpose: run_steps expands their variables when it runs them
# Creates a new project from the newest initi8 release, in the folder you run it from, and puts it on GitHub.
# cookiecutter asks its questions, with your defaults from ~/.cookiecutterrc filled in.
# Usage: path/to/initi8/scripts/new-project.sh <project-slug> [--public]. Private is the default.
set -uo pipefail
# shellcheck source=scripts/steps.sh
source "$(dirname "$0")/steps.sh"

TEMPLATE=https://github.com/niklasskoldmark/initi8
slug="${1:-}"
visibility="--private"
if [ "${2:-}" = "--public" ]; then
  visibility="--public"
fi
if [ -z "$slug" ]; then
  echo "Usage: $0 <project-slug> [--public]" >&2
  exit 2
fi

release=$(git ls-remote --tags --refs "$TEMPLATE" "v*" | python3 -c '
import re, sys
tags = [line.split("refs/tags/")[1].strip() for line in sys.stdin if "refs/tags/" in line]
tags.sort(key=lambda tag: [int(part) for part in re.findall(r"\d+", tag)])
print(tags[-1] if tags else "")
')

licenses="$(cd "$(dirname "$0")/.." && pwd)/{{cookiecutter.project_slug}}/licenses/README.md"

run_steps \
  'test ! -e "$slug" || { echo "$PWD/$slug already exists."; false; }' \
  'echo "Not sure which license to pick? Read $licenses"' \
  'test -n "$release" || { echo "initi8 has no releases."; false; }' \
  'uvx cruft create --checkout "$release" --skip CHANGELOG.md --skip README.md --skip ARCHITECTURE.md --skip AGENTS.md --skip SETUP.md --extra-context "{\"project_slug\": \"$slug\"}" "$TEMPLATE"' \
  'cd "$slug"' \
  'git init --quiet --initial-branch main' \
  'uv sync --all-extras' \
  'git add -A' \
  'git commit --quiet -m "chore: initial project from initi8 $release"' \
  'gh repo create "$slug" "$visibility" --source . --remote origin' \
  'scripts/setup.sh' \
  'git push -u origin main' \
  'echo "Created $PWD from initi8 $release. The setup steps still open are in SETUP.md, and as issues on GitHub."'
