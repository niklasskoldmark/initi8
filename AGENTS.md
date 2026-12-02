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

`ARCHITECTURE.md` has the parts, the flows and the decisions behind them.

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

## A change is done when

Go through every point. Most of them are easy to forget, because nothing fails when they're missing.

1. **The code works.** `scripts/check.sh` passes. A new hook path or option has a test in `tests/test_hooks.py`, with the option both on and off. Every behavior the task asked for has a test.
2. **`ARCHITECTURE.md`** still matches: a new part is in the code map, a changed flow is described, and a decision with a reason is under Decisions.
3. **A new option** is in `cookiecutter.json` with a prompt, handled in `hooks/post_gen_project.py`, and in the CI matrix in `.github/workflows/ci.yml`: in the template job, and in the update job's "everything on" context.
4. **The README, `ARCHITECTURE.md` and `ROADMAP.md`** cover it:
   - its own section, or a line in the right one;
   - the Variables table, for a new option;
   - the Stack table, with links to the tool's home, docs and GitHub;
   - Project layout, for new files or folders;
   - the ideas table in `ROADMAP.md`: remove a row that's done, adjust rows it changes, keep it sorted by priority, then effort. A new row gets the next free ID, one higher than any ID used before. Never renumber or reuse one.
5. **Every Mermaid diagram,** not just the one nearest the change. Most are in `ARCHITECTURE.md`. Read each one and ask whether the change belongs in it:
   - The layers;
   - Which file configures which tool;
   - A project's lifetime;
   - What happens on a commit and a push;
   - How template updates reach a project;
   - initi8's own parts;
   - in the README: Releasing initi8, and Checks for initi8 itself.
6. **Comments at the top of each file** still match: every workflow starts with what it does and when it runs, and initi8's CI lists every job. Every script starts with what it does and how to call it.
7. **The release notes:** a line in `docs/releases/unreleased.md` for each change that matters to a project, and what an existing project has to do about it.
8. **Shared copies** are the same in both places: `markdown_toc.py`, `wait_for_ci.sh`, `steps.sh`, `ship.sh` and `check.sh`. CI checks it.
9. **The generated tables of contents** are regenerated: `uv run python .github/scripts/markdown_toc.py --details --sections README.md`. So is What's new: `uv run python .github/scripts/release_notes.py readme`. pre-commit does both, and the tests check them.

## Boundaries

**Always:** run `scripts/check.sh` before you call a change done. Follow the checklist above.

**Ask first:** before adding a dependency, moving or renaming files, changing a default answer in `cookiecutter.json`, or changing something every project will get on its next update in a way it has to act on.

**Never:**

- Never edit the template's `.cruft.json`. It's a placeholder, and every project would get a `.rej` file on update.
- Never commit `.DS_Store`, `._*`, `Thumbs.db` or other system files.
- Never put secrets in the repo, in examples or in tests. Use obviously fake values.
- Never use `pull_request_target` in a workflow.
- Never name a private project in new text in this public repo. Write "a project" instead. See the lessons learned in `ARCHITECTURE.md`.
- Never put Jinja in a YAML file Dependabot reads. Cut the part out in `hooks/post_gen_project.py` instead.
