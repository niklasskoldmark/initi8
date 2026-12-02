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

The scripts in `scripts/` run the common jobs. Each one stops at the first step that fails, and lists the steps it didn't run:

| Script | What it does |
|--------|--------------|
| `scripts/check.sh` | Every check on all files, like CI |
| `scripts/ship.sh` | Pushes main, and waits for CI on that commit |
| `scripts/release.sh [patch\|minor\|major]` | Waits for CI, raises the version, writes `CHANGELOG.md`, pushes the tag and creates the GitHub release. The release starts the Publish workflow, which uploads to PyPI |
| `scripts/template-update.sh` | Brings in the newest initi8 release through a pull request. If a file doesn't merge, it stops and lists it. Fix it, then run `scripts/template-update.sh --continue` |

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

{% if cookiecutter.license == "Proprietary" %}Proprietary. All rights reserved. See [LICENSE](LICENSE).{% else %}{{cookiecutter.license}}. See [LICENSE](LICENSE).{% endif %}
