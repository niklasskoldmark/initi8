# Architecture

What {{cookiecutter.project_slug}} is made of, how the parts work together, and why they are the way they are.
Keep it short: an overview to read before changing anything. Details belong in docstrings and the README.

## Purpose

{{cookiecutter.project_description}}

## Code map

| Part | Where | What it does |
|------|-------|--------------|
| Public API | `src/{{cookiecutter.package_name}}/__init__.py` | What users import |
| Core | `src/{{cookiecutter.package_name}}/core.py` | The main code |
| Tests | `tests/` | One test file per module |
| Scripts | `scripts/` | Check, ship, release and template update |

## Flows

How data or a request moves through the parts. One line per flow.

## Decisions

Why things are the way they are. One line per decision: what was chosen, and why.

## Cleanup candidates

Duplicates, dead code and parts that drifted apart, found along the way. Clean them up as a task of their own.

## References

Standards, APIs and documentation the project depends on.
