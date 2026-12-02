# Before releases

What changed in initi8 before the first tagged release, v0.19.0. Newest first.

## 2026-12-02 — tests for initi8 itself

- `tests/` in initi8: the hooks, through cookiecutter, and `markdown_toc.py`. 66 tests, run by pre-commit and CI. See [Checks for initi8 itself](../../README.md#checks-for-initi8-itself).
- A note in [Maintaining this template](../../README.md#maintaining-this-template): never edit the placeholder `.cruft.json` in the template folder.

## 2026-12-02 — changelog sections, TOC workflow race

- A breaking change is always in the changelog, under Breaking changes, first. Before, `chore!: drop Python 3.11` was skipped like any chore. See [Commit message check](../../README.md#commit-message-check).
- `revert` and `build` get their own sections. `test` and `style` are left out, like `chore` and `ci`.
- The Markdown TOC workflow: two pushes close together no longer race. The second run waits, and pulls the first one's commit before it pushes.
- `package_name` can't be `test` or `tests`.

## 2026-12-02 — class name from the import name

- `class_name` now comes from `package_name`. `my.pkg` gave the class name `My.pkg` before, which isn't valid Python. Now it gives `MyPkg`.
- The pre-generation hook checks `class_name` too.
- `.ruff.toml` in the template folder stays. Without it, ruff in initi8 reads the template's `pyproject.toml`, which has Jinja in it, and stops with a parse error. The post-generation hook deletes it, so it never reaches a project.

## 2026-12-02 — package names, Python versions, update test

- New variable `package_name`, the import name. It comes from `project_slug`: `my-package` becomes `my_package`. Before, a hyphen in `project_slug` gave a package nobody could import. See [Variables](../../README.md#variables).
- A pre-generation hook checks `project_slug`, `package_name` and `python_requires` before any file is written.
- CI and the classifiers follow `python_requires`. A project with `>=3.13` no longer tests 3.11 and 3.12. See [Python versions](../../README.md#python-versions).
- initi8's CI tests `cruft update` from the previous commit, with the defaults and with every option on. See [Checks for initi8 itself](../../README.md#checks-for-initi8-itself).
- The Template update workflow can't run twice at the same time.
- `cruft create --skip CHANGELOG.md` keeps template updates away from the changelog. For an existing project, see [Automatically, every week](../../README.md#automatically-every-week).
- initi8 itself has an MIT LICENSE now.
- Existing projects: nothing to do. With an existing `project_slug`, `package_name` gets the same name, so no folder moves.

## 2026-12-02 — package check and release order

- CI builds the package on every push, checks it with twine, checks that `py.typed` is in the wheel, and imports the wheel in a clean environment. See [Package check](../../README.md#package-check).
- One failing Python version no longer cancels the others in the test matrix.
- `bump-my-version` now writes the changelog and updates `uv.lock` before it commits and tags. The tagged commit has its own changelog entry. `git-cliff` is no longer a separate step. See [Release workflow](../../README.md#release-workflow).
- The release commit is `chore(release): v<version>`. The old default, "Bump version: …", would have failed the commit message check.
- The generated README's License section shows the license you picked. It said MIT for every license.

## 2026-12-02 — project layout

- New section [Project layout](../../README.md#project-layout): the file tree, and how it follows Real Python's recommendations.
- Tests mirror the package: `tests/test_core.py` for `core.py`, and `tests/test_init.py` for what `__init__.py` exposes. They replace `tests/test_<project>.py`.
- `helpers.py` stays, as scratch space for the start of a project. Its docstring now says to move helpers out as the structure grows, and to keep it empty in a published version.
- TODO: deptry for dependency checks, import-linter against circular imports.
- In an existing project, `cruft update` deletes `tests/test_<project>.py` if you haven't changed it. If you have, move your tests to `test_core.py` and `test_init.py` by hand.

## 2026-12-02 — commit message check, Python 3.14 and 3.15

- Commit messages are checked against Conventional Commits, on your machine and in CI. git-cliff needs the format. See [Commit message check](../../README.md#commit-message-check).
- With a global `core.hooksPath`, add a `commit-msg` hook. The lines are in [First-time setup](../../README.md#first-time-setup-after-generation).
- Dependabot writes `ci(deps): ...` and `chore(deps): ...`, so its pull requests pass the check.
- CI tests Python 3.14 and 3.15 too. See [Python versions](../../README.md#python-versions).
- The package ships `py.typed`. Other projects' type checkers now use its type hints. See [Typed package](../../README.md#typed-package).
- `.editorconfig` gives every editor 2-space indent and the other basics. See [Editor settings](../../README.md#editor-settings).
- From a review of the stack: action pinning and docstring rules were already covered. A task runner and optional test tools went to [TODO](../../ROADMAP.md#ideas).

## 2026-12-02 — CI for initi8 itself

- initi8 now runs the checks it gives its projects: ruff, ty, zizmor, gitleaks, and pre-commit at the root. See [Checks for initi8 itself](../../README.md#checks-for-initi8-itself).
- CI generates five test projects with different options, and runs each project's checks. A broken template now fails in initi8, not in a new project.
- Dependabot updates the actions pinned in the template's workflows.
- The first run found small things, now fixed: two quoting issues in `markdown_toc.py`, an import order and a long line in the hook. The Copilot commit instruction is now two short lines.
- To start: run `uv sync` in your initi8 clone.

## 2026-12-02 — mirror checklist

- TODO note: how to mark the old host as a read-only mirror when the template moves. Git has no setting for a repo's home, so the platform settings and the README say it. See [Moving between hosts](../../ROADMAP.md#moving-between-hosts).

## 2026-12-02 — publishing ideas

- TODO: a publishing skeleton where every target ships switched off, project types, registries, marketplaces and app stores. See [Publishing targets](../../ROADMAP.md#publishing-targets) and [Project types](../../ROADMAP.md#project-types).
- TODO: moving the template and its projects between Git hosts. See [Moving between hosts](../../ROADMAP.md#moving-between-hosts).

## 2026-12-02 — one Contents box open at a time

- All Contents boxes share a name, so opening one closes the others. Moving around the page no longer leaves open boxes behind.

## 2026-12-02 — Contents box under every heading

- With a `[TOC]` tag in a file, every `##` and `###` heading also gets a small collapsed Contents box: the main sections, and the subsections of the current one. See [Table of contents](../../README.md#table-of-contents).
- This README uses it. The per-heading lists added earlier are gone, since every heading now has a box.

## 2026-12-02 — zizmor-action

- CI runs zizmor through the official [zizmor-action](https://github.com/zizmorcore/zizmor-action) instead of our own step. Findings show up in the Security tab on public repos. See [Workflow security](../../README.md#workflow-security).
- The pre-commit hook still runs zizmor locally.

## 2026-12-02 — tags at the end of headings

- `## Usage [TOC]` works too: the list goes right under the heading, and the tag leaves the heading. Before, the tag became part of the heading's name.

## 2026-12-02 — table of contents

- **Markdown TOC**: `[TOC]` or `[[_TOC_]]` becomes a table of contents on GitHub, kept up to date by a pre-commit hook and a workflow. See [Table of contents](../../README.md#table-of-contents).
- This README has a generated Contents list.

## 2026-12-02 — license choice

- **`license`** is now a choice of seven licenses, each with a one-line explanation in the prompt. See [License](../../README.md#license).
- Fixed: the project always got the MIT text, whatever the answer was. Now `LICENSE` holds the chosen license.
- pyproject.toml uses the SPDX license id (`license = "MIT"`) instead of a classifier. hatchling 1.27 or newer.
- Proprietary projects can't be uploaded to PyPI by mistake.
- MIT projects see no change in `LICENSE`.
- README: `LICENSE` in the diagram of which file configures which tool, and a clearer checklist in [Maintaining this template](../../README.md#maintaining-this-template).

## 2026-12-02 — Copilot commit messages

- New option **`copilot_commit_messages`**. See [Commit messages](../../README.md#commit-messages).
- README: more Wikipedia links in the stack table. Tools without their own article link to the concept, like linting for ruff.

## 2026-12-02 — template updates and diagrams

- **Template update workflow**: every Monday it checks initi8 for changes and opens a pull request with them. See [Staying in sync with the template](../../README.md#staying-in-sync-with-the-template).
- CI can also be started by hand or by another workflow (`workflow_dispatch`).
- README: [How it fits together](../../README.md#how-it-fits-together), with diagrams of the layers, the configuration files, a project's lifetime, commit and push, and template updates.
- README: the stack table explains each tool in plain words and links to its home page, docs, GitHub and Wikipedia. cookiecutter is now listed.
- README: a note for global `core.hooksPath`, and a [TODO](../../ROADMAP.md#ideas) list.
- Removed an extra blank line in `ci.yml` and `publish.yml`.

## 2026-12-02 — private folder

- **`private/`** for one-off scripts and notes. Only its README is committed. See [Private folder](../../README.md#private-folder).
- **VS Code runs a script in its own folder**, so output files land next to the script.

## 2026-12-02 — checks and security

- **ty** type checks in CI and pre-commit.
- **gitleaks** scans for secrets. Staged files on commit, full history in CI.
- **zizmor** lints the workflows. Its findings are fixed: actions pinned to SHAs, no kept checkout token, no cache in the publish workflow.
- **Coverage floor**: pytest fails under 80% coverage.
- **Dependabot cooldown**: 7 days before a new release is suggested.
- **uv cache** in CI, and outdated CI runs are cancelled.
- **setup-uv v10** installs Python. `actions/setup-python` is gone.
- New option **`use_integration_tests`**. See [Integration tests](../../README.md#integration-tests).

## 2026-12-02 — Swedish spell checking

- New option **`spell_languages`**. See [Spell checking](../../README.md#spell-checking).

## 2026-12-02 — Python 3.11, docstrings, doctests, Dependabot

- **Python 3.11+**. On 3.10, uv kept vulnerable versions of filelock and wcmatch, and pip-audit failed.
- **GitHub Actions v7**, and CI installs all extras.
- **Dependabot** for GitHub Actions and uv.
- **Google docstrings** enforced by ruff, with the `DOC` rules.
- **Doctests** run with pytest. Root `conftest.py` added.
- **Line length 140.**
- **VS Code**: recommended extensions, and ruff reads pyproject.toml first.
- **cSpell** config with the template's tool words.
- ruff and pre-commit lint the whole project, not only `src/` and `tests/`.

## 2026-12-01 — fixes

- pyproject.toml is rendered. It was copied with the `{{ }}` placeholders left in.
- `pytest-cov` added. `addopts` used `--cov` without it.
- New variable **`class_name`**. The class was named after the slug, which isn't a valid class name with `-`.
- Starter tests instead of an empty test file.
- The template's `.ruff.toml` is removed from generated projects. It turned linting off.
