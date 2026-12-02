#!/usr/bin/env bash
# Runs once, when the dev container is created.
# The project's .venv is a Docker volume, so the container never touches the .venv on your machine.
set -euo pipefail
sudo chown vscode .venv
uv sync --all-extras

# A fresh clone, like in Codespaces, has no git hooks yet. A clone from your machine keeps the ones it has.
# A hook installed on your machine points to its own Python. In here, it falls back to pre-commit on PATH, from .venv/bin.
if [ -d .git ] && [ ! -f .git/hooks/pre-commit ] && [ -z "$(git config core.hooksPath || true)" ]; then
  pre-commit install
fi

# A global core.hooksPath on your machine points to a folder that isn't in the container.
hooks=$(git config core.hooksPath || true)
if [ -n "$hooks" ] && [ ! -d "${hooks/#\~/$HOME}" ]; then
  echo "Warning: git's core.hooksPath is $hooks, which isn't in the container. Commits made in here skip the checks."
  echo "Run them by hand with scripts/check.sh. See Dev container in the initi8 README."
fi
