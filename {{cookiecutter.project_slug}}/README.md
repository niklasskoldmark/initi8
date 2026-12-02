# {{cookiecutter.project_slug}}

{{cookiecutter.project_description}}
{%- if cookiecutter.markdown_toc == "true" %}

<!-- TOC start: generated from [TOC]. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Install](#install)
- [Usage](#usage)
- [Development](#development)
  - [Release workflow](#release-workflow)
- [Changelog](#changelog)
- [License](#license)

</details>
<!-- TOC end -->
{%- endif %}

## Install

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- **Install**
- [Usage](#usage)
- [Development](#development)
- [Changelog](#changelog)
- [License](#license)

</details>
<!-- TOC end -->

```bash
pip install {{cookiecutter.project_slug}}
# or
uv add {{cookiecutter.project_slug}}
```

## Usage

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Install](#install)
- **Usage**
- [Development](#development)
- [Changelog](#changelog)
- [License](#license)

</details>
<!-- TOC end -->

```python
import {{cookiecutter.package_name}}
```

## Development

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Install](#install)
- [Usage](#usage)
- **Development**
  - [Release workflow](#release-workflow)
- [Changelog](#changelog)
- [License](#license)

</details>
<!-- TOC end -->

```bash
git clone https://github.com/{{cookiecutter.github_username}}/{{cookiecutter.project_slug}}
cd {{cookiecutter.project_slug}}
uv sync
uv run pytest
uv run pre-commit run --all-files
```

### Release workflow

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Install](#install)
- [Usage](#usage)
- [Development](#development)
  - **Release workflow**
- [Changelog](#changelog)
- [License](#license)

</details>
<!-- TOC end -->

```bash
uv run bump-my-version bump patch
git push --follow-tags
gh release create v0.1.1 --generate-notes
```

`bump-my-version` raises the version, writes `CHANGELOG.md`, commits and tags.
Use `patch`, `minor` or `major`.
The GitHub release starts the Publish workflow, which uploads to PyPI.

## Changelog

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Install](#install)
- [Usage](#usage)
- [Development](#development)
- **Changelog**
- [License](#license)

</details>
<!-- TOC end -->

See [CHANGELOG.md](CHANGELOG.md).

## License

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Install](#install)
- [Usage](#usage)
- [Development](#development)
- [Changelog](#changelog)
- **License**

</details>
<!-- TOC end -->

{% if cookiecutter.license == "Proprietary" %}Proprietary. All rights reserved. See [LICENSE](LICENSE).{% else %}{{cookiecutter.license}}. See [LICENSE](LICENSE).{% endif %}
