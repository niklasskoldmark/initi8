# AGENTS.md

Instructions for coding assistants working on {{cookiecutter.project_slug}}. People are welcome to read it too.
`README.md` says what the project does. This file says how to work on it.

## Layout

- `src/{{cookiecutter.package_name}}/` is the package. `__init__.py` holds the public API.
- `tests/` has one test file per module. Doctests in docstrings run too.
- `scripts/` runs the common jobs: `check.sh`, `ship.sh`, `release.sh` and `template-update.sh`.
- `private/` is for local files. It's kept out of git.

## Commands

```bash
uv sync --all-extras
scripts/check.sh
uv run pytest
```

`scripts/check.sh` runs every check: ruff, ty, pytest, deptry, gitleaks and zizmor. Run it before you call a change done.
Add packages with `uv add <package>`, never by editing `uv.lock`.

## How to write

- 2-space indent, in every language. Lines up to 140 characters.
- Short sentences, one idea each, in docs, comments and docstrings. Split a long sentence instead of joining clauses with commas.
- Google-style docstrings, with Args, Returns and Raises. ruff checks them.
- Type hints on every function. ty checks them.
- Commit messages are Conventional Commits, like `feat: add a parser`. git-cliff writes the changelog from them. No `Co-Authored-By` or other trailers.

## Prefer what already exists

Use the standard library, or a well-known and maintained package, before writing code of your own.
Code you write is code someone has to maintain.

- Check the standard library first.
- Then widely used packages with active maintenance.
- Write your own only when nothing fits. Say why in a comment.

The README's Conventions section lists the choices already made: httpx for HTTP, SQLModel for stored data, Pydantic at the edges, dataclasses for small internal values.

## A change is done when

1. `scripts/check.sh` passes, and new code has tests. Coverage stays at 80% or more.
2. Docstrings describe what changed, with an example where it helps.
3. `README.md` still matches: usage examples, and any diagram or table that the change touches.
4. Comments at the top of each workflow and script still say what it does.
5. New packages are in `pyproject.toml`, through `uv add`, so deptry finds them.

## Files from the template

This project came from the initi8 template, and `scripts/template-update.sh` brings in its updates.
Files that came from the template merge on every update. A change to them here can conflict later.

- Never edit `.cruft.json` by hand.
- Don't edit `CHANGELOG.md`. git-cliff writes it.
- A fix that every project needs belongs in initi8, not here.

## Never

- Never put secrets in the repo, in examples or in tests. Use obviously fake values.
- Never commit `.DS_Store`, `._*`, `Thumbs.db` or other system files.
- Never use `pull_request_target` in a workflow.

## Project notes

Add what's specific to this project below: its domain words, external services, and decisions an assistant should know about.
