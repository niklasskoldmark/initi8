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
uv run pytest
uv run pre-commit run --all-files
```

### Release workflow

```bash
uv run bump-my-version bump patch
git push --follow-tags
gh release create v0.1.1 --generate-notes
```

`bump-my-version` raises the version, writes `CHANGELOG.md`, commits and tags.
Use `patch`, `minor` or `major`.
The GitHub release starts the Publish workflow, which uploads to PyPI.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

{% if cookiecutter.license == "Proprietary" %}Proprietary. All rights reserved. See [LICENSE](LICENSE).{% else %}{{cookiecutter.license}}. See [LICENSE](LICENSE).{% endif %}
