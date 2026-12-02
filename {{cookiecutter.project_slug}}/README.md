# {{cookiecutter.project_slug}}

{{cookiecutter.project_description}}
{%- if cookiecutter.markdown_toc == "true" %}

[TOC]
{%- endif %}

## Install

```bash
pip install {{cookiecutter.project_slug}}
# or
uv add {{cookiecutter.project_slug}}
```

## Usage

```python
import {{cookiecutter.package_name}}
```

## Development

```bash
git clone https://github.com/{{cookiecutter.github_username}}/{{cookiecutter.project_slug}}
cd {{cookiecutter.project_slug}}
uv sync
```
{%- if cookiecutter.use_devcontainer == "true" %}

Or open it in the dev container: **Dev Containers: Reopen in Container** in VS Code, or a Codespace on GitHub. It has uv and the extensions in place, and sees only this folder.
{%- endif %}

The scripts in `scripts/` run the common jobs. Each one stops at the first step that fails, and lists the steps it didn't run:

| Script | What it does |
|--------|--------------|
| `scripts/check.sh` | Every check on all files, like CI |
| `scripts/ship.sh` | Pushes main, and waits for CI on that commit |
| `scripts/release.sh [patch\|minor\|major]` | Waits for CI, raises the version, writes `CHANGELOG.md`, pushes the tag and creates the GitHub release. The release starts the Publish workflow, which uploads to PyPI |
| `scripts/template-update.sh` | Brings in the newest initi8 release through a pull request. If a file doesn't merge, it stops and lists it. Fix it, then run `scripts/template-update.sh --continue` |

## Conventions

The choices this project makes once, so they don't need deciding again. ruff enforces the ones it can.

- **HTTP:** httpx, not requests. It has the same API for sync and async code, and timeouts by default. ruff stops an `import requests`.
- **Stored data:** SQLModel. One class is the table, the validation and the API schema. SQLAlchemy is underneath for complex queries.
- **Data at the edges:** Pydantic for API payloads and files you read. pydantic-settings for configuration from the environment and `.env`.
- **Small internal values:** dataclasses, when nothing is stored or validated.

{% if cookiecutter.use_settings == "true" -%}
## Configuration

Settings and secrets come from outside the project folder. Each one is taken from the first place that has it: an environment variable, `.env`, a file in `~/.config/{{cookiecutter.project_slug}}/secrets/`, or the system's keychain. `.env` holds only names, URLs and paths. See `src/{{cookiecutter.package_name}}/settings.py`.

```bash
cp .env.example .env
uvx keyring set {{cookiecutter.project_slug}} api_token
```

{% endif -%}
## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

{% if cookiecutter.license == "Proprietary" %}Proprietary. All rights reserved. See [LICENSE](LICENSE).{% else %}{{cookiecutter.license}}. See [LICENSE](LICENSE).{% endif %}
