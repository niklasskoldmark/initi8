# Contributing to {{cookiecutter.project_slug}}

How to work on the project: setup, checks, conventions and releases.
This file comes from the initi8 template, and template updates keep it current. Put notes of your own under Project notes at the end, or in `README.md`.

## Setup

```bash
git clone https://github.com/{{cookiecutter.github_username}}/{{cookiecutter.project_slug}}
cd {{cookiecutter.project_slug}}
uv sync --all-extras
uv run pre-commit install
```
{%- if cookiecutter.use_devcontainer == "true" %}

Or open it in the dev container: **Dev Containers: Reopen in Container** in VS Code, or a Codespace on GitHub. It has uv and the extensions in place, and sees only this folder.
{%- endif %}

## Scripts

The scripts in `scripts/` run the common jobs. Each one stops at the first step that fails, and lists the steps it didn't run:

| Script | What it does |
|--------|--------------|
| `scripts/setup.sh` | Does the one-time GitHub settings in `SETUP.md` that it can, and ticks the boxes of the ones that are done |
| `scripts/github-app.sh` | Creates the GitHub App for template updates, or connects the one you made before, and stores it in this repo |
| `scripts/check.sh` | Every check on all files, like CI |
| `scripts/ship.sh` | Pushes main, and waits for CI on that commit |
| `scripts/release.sh [patch\|minor\|major]` | Waits for CI, raises the version, writes `CHANGELOG.md` and pushes the tag. The tag starts the Release workflow, which creates the GitHub release, and the Publish workflow, which uploads to PyPI |
| `scripts/template-update.sh` | Brings in the newest initi8 release through a pull request. If a file doesn't merge, it stops and lists it. Fix it, then run `scripts/template-update.sh --continue` |
| `scripts/template-update.sh --enable <option>` | Turns on a template option, like `use_settings`, through a pull request of its own |

## Commits

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org), like `feat: add a parser` or `fix: handle an empty answer`. git-cliff writes `CHANGELOG.md` from them, and a check stops other formats. One commit per topic.

## Conventions

The choices this project makes once, so they don't need deciding again. ruff enforces the ones it can.

- **HTTP:** httpx, not requests. It has the same API for sync and async code, and timeouts by default. ruff stops an `import requests`.
- **Stored data:** SQLModel. One class is the table, the validation and the API schema. SQLAlchemy is underneath for complex queries.
- **Data at the edges:** Pydantic for API payloads and files you read. pydantic-settings for configuration from the environment and `.env`.
- **Small internal values:** dataclasses, when nothing is stored or validated.
- **Secrets:** outside the project folder. Never in `.env`, examples or tests.

{% if cookiecutter.use_settings == "true" -%}
## Configuration

Settings and secrets come from outside the project folder. Each one is taken from the first place that has it: an environment variable, `.env`, a file in `~/.config/{{cookiecutter.project_slug}}/secrets/`, or the system's keychain. `.env` holds only names, URLs and paths. See `src/{{cookiecutter.package_name}}/settings.py`.

```bash
cp .env.example .env
uvx keyring set {{cookiecutter.project_slug}} api_token
```

{% endif -%}
## Coding assistants

`AGENTS.md` tells coding assistants how to work on the project, and `ARCHITECTURE.md` gives them the overview. People are welcome to read both.

## Project notes

Add what's specific to working on this project below.
