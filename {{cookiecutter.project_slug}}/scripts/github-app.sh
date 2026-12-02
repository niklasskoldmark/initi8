#!/usr/bin/env bash
# Creates the GitHub App for template updates, or connects the one you made before, and stores it in this repo.
# Then the weekly Template update workflow opens pull requests, instead of issues.
# Usage: scripts/github-app.sh [--name NAME] [--org ORGANIZATION] [--new]
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
python3 .github/scripts/github_app.py "$@"
