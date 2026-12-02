# tests

Tests for initi8 itself. `uv run pytest` runs them, and pre-commit runs them on every commit.

- `conftest.py`: fixtures. `generate` creates a project from the tracked files only.
- `test_hooks.py`: the hooks. What each answer and option does to a generated project.
- `test_readme.py`: the README's tables of contents, What's new, and links. Also that both `AGENTS.md` files share their Working style section.
- `test_release_notes.py`: `.github/scripts/release_notes.py`.
- `test_markdown_toc.py`: `.github/scripts/markdown_toc.py`.
- `test_scripts.py`: the shell scripts with logic of their own, like how `template-update.sh` finds files that still need fixing.
