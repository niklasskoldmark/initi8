# .github/scripts

Scripts that workflows and pre-commit run. Tests for the Python ones are in `tests/`.

- `markdown_toc.py`: turns `[TOC]` into a table of contents, with a box under every heading. Also in the template.
- `release_notes.py`: checks and prepares the notes in `docs/releases/`, and writes What's new in the README.
- `wait_for_ci.sh`: waits for a workflow run on the current commit, and fails if it fails. Also in the template.
