# initi8

Cookiecutter template for Python packages — Niklas Sköldmark's canonical stack.

## Stack

- **uv**                — dependency management and virtual environments
- **hatchling**         — build backend
- **ruff**              — linting and formatting (2-space indent, line length 140, Google-style docstrings enforced)
- **pytest**            — testing, including doctests from the docstrings' Examples sections
- **bump-my-version**   — semver version bumping (syncs pyproject.toml + `__init__.py`)
- **git-cliff**         — changelog generation from conventional commits
- **pre-commit**        — ruff check, ruff format, pytest on commit
- **pip-audit**         — dependency vulnerability scanning
- **GitHub Actions**    — CI (test matrix 3.11–3.13) + publish (OIDC trusted publishing)
- **Dependabot**        — weekly PRs for outdated GitHub Actions and packages in uv.lock
- **cSpell**            — spell checking in VS Code, project words in `cspell.config.yaml`

## Usage

### Create a new project

```bash
# with cruft (recommended — tracks template updates)
uvx cruft create https://github.com/niklasskoldmark/initi8

# with cookiecutter
uvx cookiecutter https://github.com/niklasskoldmark/initi8
```

### Variables

| Variable              | Default               | Description                                |
|-----------------------|-----------------------|--------------------------------------------|
| `project_slug`        | `mypackage`           | Package name (PyPI slug, repo name)        |
| `class_name`          | from `project_slug`   | Main class name, e.g. `my_package` → `MyPackage` |
| `project_description` | `A short description` | One-line description                       |
| `author_name`         | `Niklas Sköldmark`    | Author name for pyproject.toml and LICENSE |
| `github_username`     | `niklasskoldmark`     | GitHub username for URLs                   |
| `python_requires`     | `>=3.11`              | Minimum Python version                     |
| `initial_version`     | `0.1.0`               | Starting version                           |
| `license`             | `MIT`                 | License                                    |
| `use_mkdocs`          | `false`               | Docs site with mkdocs-material             |
| `spell_languages`     | `en`                  | `en,sv` adds the Swedish dictionary        |

### First-time setup after generation

```bash
cd <project_slug>
git init
uv sync --all-extras
uv run pre-commit install
git add .
git commit -m "chore: initial project from initi8 template"
```

### Release workflow

```bash
# bump version
uv run bump-my-version bump patch   # 0.1.0 → 0.1.1
uv run bump-my-version bump minor   # 0.1.0 → 0.2.0
uv run bump-my-version bump major   # 0.1.0 → 1.0.0

# regenerate changelog from conventional commits
uv run git-cliff -o CHANGELOG.md

# push — tag triggers GitHub Actions publish to PyPI
git push --follow-tags
```

### Syncing with template updates (cruft)

Cruft needs the full URL. It does not expand `gh:` shortcuts.

```bash
uvx cruft check    # see if template has updates
uvx cruft update   # apply template updates as a diff
```

## PyPI trusted publishing setup

In your PyPI project settings, add a trusted publisher:
- Owner:        `<github_username>`
- Repository:   `<project_slug>`
- Workflow:     `publish.yml`
- Environment:  `pypi`

No API tokens needed.
