# Architecture

What {{cookiecutter.project_slug}} is made of, how the parts work together, and why they are the way they are.
An overview for people and coding assistants, to read before changing anything. Keep it short, with diagrams where they help. Details belong in docstrings and the README.

## Purpose

{{cookiecutter.project_description}}

## Overview

Replace this with a diagram of the real parts as the project grows. GitHub shows Mermaid diagrams as pictures. Blue and rounded is a program, yellow and square is code or a file, green and six-sided is a service.

```mermaid
flowchart LR
  user("your code or a script"):::tool
  api["{{cookiecutter.package_name}}<br>the public API"]:::file
  core["core.py<br>the main code"]:::file
  ext{% raw %}{{"external services"}}{% endraw %}:::service

  user --> api --> core --> ext

  classDef tool fill:#dbeafe,stroke:#1e40af,color:#0b1220
  classDef file fill:#fef9c3,stroke:#a16207,color:#0b1220
  classDef service fill:#dcfce7,stroke:#15803d,color:#0b1220
```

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

## Lessons learned

Mistakes that got past the checks once. Turn each into a test where you can. List the rest here: what went wrong, and what to do instead.

| What went wrong | What to do instead | Guarded by |
|-----------------|--------------------|------------|

## Cleanup candidates

Duplicates, dead code and parts that drifted apart, found along the way. Clean them up as a task of their own.

## References

Standards, APIs and documentation the project depends on.
