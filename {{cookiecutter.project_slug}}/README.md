# {{cookiecutter.project_slug}}

[![CI](https://github.com/{{cookiecutter.github_username}}/{{cookiecutter.project_slug}}/actions/workflows/ci.yml/badge.svg)](https://github.com/{{cookiecutter.github_username}}/{{cookiecutter.project_slug}}/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-{{ cookiecutter.license | replace("-", "--") }}-blue)](LICENSE)

{{cookiecutter.project_description}}
{%- if cookiecutter.markdown_toc == "true" %}

[TOC]
{%- endif %}

## Features

- What the package does, one line per feature.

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

## Configuration

The settings the package reads, and where it reads them from. Write "None" if it reads none.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md): how to set up, the scripts for checks and releases, and the conventions the code follows.

## Security

See [SECURITY.md](SECURITY.md) for how to report a vulnerability.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

{% if cookiecutter.license == "Proprietary" %}Proprietary. All rights reserved. See [LICENSE](LICENSE).{% else %}{{cookiecutter.license}}. See [LICENSE](LICENSE).{% endif %}
