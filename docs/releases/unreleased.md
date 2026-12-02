# Unreleased

## Spelling

- The spell checker knows the template's own words: pypi, pycache, htmlcov, mypy, pydantic, sqlalchemy, conftest, deptry, zizmor and more. VS Code's Problems tab no longer fills up with them.
- It skips `.cruft.json`, where names with letters like ö are written as escape codes.
- The author's name and GitHub account come from your answers, instead of a fixed name.

## Merge leftovers

- pre-commit now stops a commit with conflict markers left in it, or a TOML or YAML file that no longer parses, like a duplicate key in `pyproject.toml`. Both happened in sweidentipy after template updates. initi8 checks its own files the same way.
- Two more lessons learned in `ARCHITECTURE.md`, with what guards them now.

## Roadmap IDs

- Every idea in `ROADMAP.md` has an ID, like R7, to refer to it in conversations, issues and commits. IDs never change or get reused. A test checks that they're unique, and that the table stays sorted.
- The meta branch for issues that follow the repo moved to the ice box, priority 5.

## Setup checklist (R1)

- Every project gets `SETUP.md`: the one-time GitHub settings it needs, as a checklist built from your answers. Dependabot alerts and security updates, private vulnerability reporting, push protection, credentials for template updates, PyPI trusted publishing, Pages and integration test secrets. See [Setup checklist](../../README.md#setup-checklist).
- `scripts/setup.sh` does the steps `gh` can do, checks the rest, prints TRUE, FALSE or MANUAL for each, and ticks the boxes that are done.
- A new Setup workflow opens an issue for each open step, and closes it when its box is ticked. Closing an issue as not planned skips the step.
- `scripts/new-project.sh` runs the setup before the first push.

Existing projects: the update changes `cspell.config.yaml` and `.pre-commit-config.yaml`. pre-commit installs the new hooks on the next commit. The update also adds `SETUP.md`, `scripts/setup.sh` and the Setup workflow. Run `scripts/setup.sh`, then add `"SETUP.md"` to `"skip"` in `.cruft.json`.
