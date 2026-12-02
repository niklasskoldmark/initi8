# AGENTS.md

Instructions for coding assistants working on {{cookiecutter.project_slug}}. People are welcome to read it too.
`README.md` says what the project does. This file says how to work on it.
The template keeps the marked blocks current. Add your own text outside them, under Project notes at the end. To keep a block as your own, replace its two markers with `<!-- initi8:own <name> -->`.

<!-- initi8:begin layout -->
## Layout

- `src/{{cookiecutter.package_name}}/` is the package. `__init__.py` holds the public API.
- `tests/` has one test file per module. Doctests in docstrings run too.
- `scripts/` runs the common jobs: `check.sh`, `ship.sh`, `release.sh` and `template-update.sh`.
- `private/` is for local files. It's kept out of git.

`ARCHITECTURE.md` has the parts, how they work together, and the decisions behind them.

<!-- initi8:end layout -->

<!-- initi8:begin commands -->
## Commands

```bash
uv sync --all-extras
scripts/check.sh
uv run pytest
```

`scripts/check.sh` runs every check: ruff, ty, pytest, deptry, gitleaks and zizmor. Run it before you call a change done.
Add packages with `uv add <package>`, never by editing `uv.lock`.

<!-- initi8:end commands -->

<!-- initi8:begin how-to-write -->
## How to write

- 2-space indent, in every language. Lines up to 140 characters.
- Short sentences, one idea each, in docs, comments and docstrings. Split a long sentence instead of joining clauses with commas.
- Google-style docstrings, with Args, Returns and Raises. ruff checks them.
- Type hints on every function. ty checks them.
- Commit messages are Conventional Commits, like `feat: add a parser`. git-cliff writes the changelog from them. No `Co-Authored-By` or other trailers.

<!-- initi8:end how-to-write -->

<!-- initi8:begin prefer-what-exists -->
## Prefer what already exists

Use the standard library, or a well-known and maintained package, before writing code of your own.
Code you write is code someone has to maintain.

- Check the standard library first.
- Then widely used packages with active maintenance.
- Write your own only when nothing fits. Say why in a comment.

`CONTRIBUTING.md`'s Conventions section lists the choices already made: httpx for HTTP, SQLModel for stored data, Pydantic at the edges, dataclasses for small internal values.

<!-- initi8:end prefer-what-exists -->

<!-- initi8:begin working-style -->
## Working style

These rules come from mistakes coding assistants often make. Follow them even when another way looks smarter.

**Know the project first.** Read `ARCHITECTURE.md` before you start. It says what the project does, its parts, the decisions behind them, and the lessons learned so far. The task tells you what to change. That file tells you what the change has to fit into.

**Fit in.** Before you write, read the code next to where the change goes. Use its names, its structure and its patterns. A new function looks like its neighbors. A new file is named like the files beside it.

**Change as little as the task needs.** Don't refactor, rename, move or reformat code the task didn't ask about. If you think a bigger change is worth it, say so and ask first.

**One way to do each thing.** Before you write a function, search for one that already does it, and extend that one. When new code replaces old code, delete the old code and move every caller over, in the same change. Never leave a `_v2`, a `new_` or a near copy next to the original.

**Tests record what was asked.** Every behavior a task asks for gets a test. Name the test after the behavior, like `test_rejects_a_hyphen_in_the_package_name`. When you change a function, read its tests first. They hold what earlier tasks required of it. Never delete or weaken a test to make a change pass. If a requirement really changed, ask first, then update the test in the same change.

**Turn a mistake into a guard.** When something passed the checks but broke later, add a test or a check that would have caught it. If no test can, add a line under Lessons learned in `ARCHITECTURE.md`: what went wrong, and what to do instead.

**Readable over clever.** This code runs scripts and integrations, not a search engine. Spend some CPU to make it easy to read:

| Prefer | Over |
|--------|------|
| a plain `for` loop with a clear body | a nested comprehension or a long chain of calls |
| a named variable for each step | one expression that does everything |
| `if` and `else` on their own lines | stacked conditional expressions |
| a descriptive name, like `active_users` | a short one, like `au` |
| the obvious way, until a measurement says it's too slow | an optimization nobody asked for |

**Document briefly, where people look.**

- A docstring's first line says what the function does. Add Args, Returns and Raises. Add more only when the code can't say it.
- A comment says why, not what. No comments that repeat the code, and no history of changes. git has that.
- A folder with more than a few files has a `README.md`: one or two sentences on what the folder is for, then one line per file. Update it when you add, rename or remove a file there.
- No walls of text. If a README section grows past a screen, split it or cut it.

**One commit per topic.** A change to a new feature and a fix to an old one are two commits, each with its own message. Don't mix a refactor, a fix and a feature in one commit. Several commits can still go in one pull request or one patch series.

**Suggest a cleanup, don't start one.** When you see duplicates, dead code, or parts that drifted apart, don't fix them in the middle of another task. Add them to Cleanup candidates in `ARCHITECTURE.md`, and mention them at the end of your answer. When that list has grown, or a few features have landed since the last pass, suggest a cleanup pass over the whole project: refactor, consolidate and streamline, as a task of its own.

<!-- initi8:end working-style -->

<!-- initi8:begin done-checklist -->
## A change is done when

1. `scripts/check.sh` passes. Every behavior the task asked for has a test. Coverage stays at 80% or more.
2. `ARCHITECTURE.md` still matches: a new part is in the code map, a changed flow is described, and a decision with a reason is under Decisions.
3. Docstrings describe what changed, with an example where it helps. `CONTRIBUTING.md` still matches how to set up, check and release.
4. `README.md` still matches: usage examples, and any diagram or table that the change touches.
5. Comments at the top of each workflow and script still say what it does.
6. New packages are in `pyproject.toml`, through `uv add`, so deptry finds them.

<!-- initi8:end done-checklist -->

<!-- initi8:begin files-from-the-template -->
## Files from the template

This project came from the initi8 template, and `scripts/template-update.sh` brings in its updates.
Most files that came from the template merge on every update. A change to them here can conflict later.
`README.md`, `ARCHITECTURE.md`, `SETUP.md` and `CHANGELOG.md` are the project's own: updates skip them. In `AGENTS.md`, updates only replace the marked blocks.

- Never edit `.cruft.json` by hand, except its `skip` list.
- Don't edit `CHANGELOG.md`. git-cliff writes it.
- A fix that every project needs belongs in initi8, not here.

<!-- initi8:end files-from-the-template -->

<!-- initi8:begin boundaries -->
## Boundaries

**Always:** run `scripts/check.sh` before you call a change done.

**Ask first:** before adding a dependency, moving or renaming files, changing the public API in `__init__.py`, or deleting tests.

**Never:**

- Never put secrets in the repo, in `.env`, in examples or in tests. Use obviously fake values. Secrets live outside the project folder: the keychain, `~/.config/{{cookiecutter.project_slug}}/`, or a password manager.
- Never commit `.DS_Store`, `._*`, `Thumbs.db` or other system files.
- Never use `pull_request_target` in a workflow.

<!-- initi8:end boundaries -->

## Project notes

Add what's specific to this project below: its domain words, external services, and decisions an assistant should know about.
