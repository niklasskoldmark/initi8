# {{cookiecutter.project_slug}}

{{cookiecutter.project_description}}

## Install

```bash
pip install {{cookiecutter.project_slug}}
# or
uv add {{cookiecutter.project_slug}}
```

## Usage

```python
import {{cookiecutter.project_slug}}
```

## Development

```bash
git clone https://github.com/{{cookiecutter.github_username}}/{{cookiecutter.project_slug}}
cd {{cookiecutter.project_slug}}
uv sync
uv run pytest
uv run ruff check src/ tests/
```

### Release workflow

```bash
# bump version (patch / minor / major)
uv run bump-my-version bump patch

# generate / update changelog
uv run git-cliff -o CHANGELOG.md

# push tag — GitHub Actions publishes to PyPI automatically
git push --follow-tags
```

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

MIT — see [LICENSE](LICENSE).
