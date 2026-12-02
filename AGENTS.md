# AGENTS.md

Instructions for coding assistants working on initi8. People are welcome to read it too.
The README explains what initi8 is and how it works. This file says how to change it without leaving anything behind.

## What this repo is

initi8 is a cookiecutter and cruft template for Python packages.

- `{{cookiecutter.project_slug}}/` is the template. Everything in it ends up in generated projects.
- `cookiecutter.json` holds the questions and their defaults.
- `hooks/` checks the answers before generation, and removes or changes the optional parts after it.
- `tests/` tests the hooks, the README and the scripts in `.github/scripts/`.
- `scripts/` and `.github/scripts/` are initi8's own scripts. Some of them have copies in the template.
- `docs/releases/` holds the release notes. `unreleased.md` collects them until the next release.

## Commands

```bash
uv sync
scripts/check.sh
uv run pytest
```

`scripts/check.sh` runs every check pre-commit runs. Run it before you call a change done.

## How to write

- 2-space indent, in every language. Lines up to 140 characters.
- Short sentences, one idea each, in docs, comments and docstrings. Split a long sentence instead of joining clauses with commas.
- Google-style docstrings. ruff checks them.
- Commit messages are Conventional Commits, like `feat: add a dev container option`. No `Co-Authored-By` or other trailers.
- Plain words over jargon. When a tool or term needs explaining, link to its docs.

## Prefer what already exists

Use the standard library, or a well-known and maintained package, before writing code of your own.
Code you write is code someone has to maintain.

- Check the standard library first.
- Then widely used packages with active maintenance, like httpx, Pydantic or SQLModel.
- Then a tool's own feature, like a ruff rule, a pre-commit hook or a GitHub Action, before a script.
- Write your own only when nothing fits. Say why in a comment.

## A change is done when

Go through every point. Most of them are easy to forget, because nothing fails when they're missing.

1. **The code works.** `scripts/check.sh` passes. A new hook path or option has a test in `tests/test_hooks.py`, with the option both on and off.
2. **A new option** is in `cookiecutter.json` with a prompt, handled in `hooks/post_gen_project.py`, and in the CI matrix in `.github/workflows/ci.yml`: in the template job, and in the update job's "everything on" context.
3. **The README** covers it:
   - its own section, or a line in the right one;
   - the Variables table, for a new option;
   - the Stack table, with links to the tool's home, docs and GitHub;
   - Project layout, for new files or folders;
   - the TODO table: remove a row that's done, adjust rows it changes, keep it sorted by priority, then effort.
4. **Every Mermaid diagram,** not just the one nearest the change. Read each one and ask whether the change belongs in it:
   - The layers;
   - Which file configures which tool;
   - A project's lifetime;
   - What happens on a commit and a push;
   - How template updates reach a project;
   - initi8's release, and Checks for initi8 itself.
5. **Comments at the top of each file** still match: every workflow starts with what it does and when it runs, and initi8's CI lists every job. Every script starts with what it does and how to call it.
6. **The release notes:** a line in `docs/releases/unreleased.md` for each change that matters to a project, and what an existing project has to do about it.
7. **Shared copies** are the same in both places: `markdown_toc.py`, `wait_for_ci.sh`, `steps.sh`, `ship.sh` and `check.sh`. CI checks it.
8. **The generated tables of contents** are regenerated: `uv run python .github/scripts/markdown_toc.py --details --sections README.md`. So is What's new: `uv run python .github/scripts/release_notes.py readme`. pre-commit does both, and the tests check them.

## Never

- Never edit the template's `.cruft.json`. It's a placeholder, and every project would get a `.rej` file on update.
- Never commit `.DS_Store`, `._*`, `Thumbs.db` or other system files.
- Never put secrets in the repo, in examples or in tests. Use obviously fake values.
- Never use `pull_request_target` in a workflow.
- Never put Jinja in a YAML file Dependabot reads. Cut the part out in `hooks/post_gen_project.py` instead.
