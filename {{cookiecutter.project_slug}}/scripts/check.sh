#!/usr/bin/env bash
# Runs every check on all files, like CI does: lint, format, types, tests, workflows and secrets.
# Usage: scripts/check.sh
set -uo pipefail
cd "$(git rev-parse --show-toplevel)" || exit 1
uv run pre-commit run --all-files
