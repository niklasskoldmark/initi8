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

See [CONTRIBUTING.md](CONTRIBUTING.md): how to set up, the scripts for checks and releases, and the conventions the code follows.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

{% if cookiecutter.license == "Proprietary" %}Proprietary. All rights reserved. See [LICENSE](LICENSE).{% else %}{{cookiecutter.license}}. See [LICENSE](LICENSE).{% endif %}
