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

Existing projects: the update changes `cspell.config.yaml` and `.pre-commit-config.yaml`. pre-commit installs the new hooks on the next commit.
