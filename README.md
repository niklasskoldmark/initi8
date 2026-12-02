# initi8

Cookiecutter template for Python packages — Niklas Sköldmark's canonical stack.

## Stack

| Tool               | What it does                                                                 |
|--------------------|------------------------------------------------------------------------------|
| **uv**             | Dependencies, virtual environments and Python versions                       |
| **hatchling**      | Build backend                                                                |
| **ruff**           | Linting and formatting. 2-space indent, line length 140, Google docstrings   |
| **ty**             | Type checking                                                                |
| **pytest**         | Tests and doctests, with coverage. Fails under 80% coverage                  |
| **pip-audit**      | Checks dependencies for known vulnerabilities                                |
| **gitleaks**       | Finds tokens, keys and passwords in commits                                  |
| **zizmor**         | Security lint for the GitHub Actions workflows                               |
| **pre-commit**     | Runs the checks on every commit                                              |
| **GitHub Actions** | CI, security checks, publishing to PyPI and optional integration tests      |
| **Dependabot**     | Weekly PRs for outdated actions and packages                                 |
| **bump-my-version**| Version bumps in pyproject.toml and `__init__.py`                            |
| **git-cliff**      | Changelog from conventional commits                                          |
| **cSpell**         | Spell checking in VS Code. English, or English and Swedish                   |
| **cruft**          | Keeps a generated project connected to this template                         |

## Usage

### Create a new project

```bash
# with cruft (recommended — tracks template updates)
uvx cruft create https://github.com/niklasskoldmark/initi8

# with cookiecutter
uvx cookiecutter https://github.com/niklasskoldmark/initi8
```

### Variables

| Variable                | Default               | Description                                                      |
|-------------------------|-----------------------|------------------------------------------------------------------|
| `project_slug`          | `mypackage`           | Package name (PyPI slug, repo name)                              |
| `class_name`            | from `project_slug`   | Main class name, e.g. `my_package` → `MyPackage`                 |
| `project_description`   | `A short description` | One-line description                                             |
| `author_name`           | `Niklas Sköldmark`    | Author name for pyproject.toml and LICENSE                       |
| `github_username`       | `niklasskoldmark`     | GitHub username for URLs                                         |
| `python_requires`       | `>=3.11`              | Minimum Python version                                           |
| `initial_version`       | `0.1.0`               | Starting version                                                 |
| `license`               | `MIT`                 | License                                                          |
| `use_mkdocs`            | `false`               | Docs site with mkdocs-material, deployed to GitHub Pages         |
| `use_integration_tests` | `false`               | `tests/integration` and a workflow that runs it with secrets     |
| `spell_languages`       | `en`                  | `en,sv` adds the Swedish dictionary. See [Spell checking](#spell-checking) |

### First-time setup after generation

```bash
cd <project_slug>
git init
uv sync --all-extras
uv run pre-commit install
git add .
git commit -m "chore: initial project from initi8 template"
```

Install the recommended VS Code extensions when VS Code asks. They are listed in `.vscode/extensions.json`.

## Checks in a generated project

Every check runs in two places.
pre-commit runs it on your machine before each commit.
CI runs it on GitHub for every push and pull request to `main`.
A new push to the same branch cancels the CI run that is still going.

| Check            | Command                                 | Fails when                                                        |
|------------------|-----------------------------------------|-------------------------------------------------------------------|
| Lint             | `uv run ruff check`                     | Code breaks a ruff rule                                           |
| Format           | `uv run ruff format --check`            | Code is not formatted. Fix with `uv run ruff format`              |
| Types            | `uv run ty check`                       | Types don't add up                                                |
| Tests            | `uv run pytest`                         | A test or doctest fails, or coverage is under 80%                 |
| Vulnerabilities  | `uv run pip-audit`                      | A dependency has a known vulnerability. CI only                   |
| Secrets          | gitleaks                                | A token, key or password is in the commit                         |
| Workflows        | `uv run zizmor --offline .github`       | A workflow has an unsafe pattern                                  |

Run all of them by hand with `uv run pre-commit run --all-files`.

### Docstrings

Docstrings use the Google style, with `Args:`, `Returns:`, `Raises:` and `Examples:` sections.
ruff checks that the sections match the code.
A function that returns something needs `Returns:`.
A function that raises needs `Raises:`.

### Doctests

The `Examples:` sections in docstrings run as tests.
pytest imports every module under `src/` to find them.
If a module needs an optional dependency that isn't installed, add its path to `collect_ignore` in `conftest.py`.

### Coverage floor

pytest fails when total coverage is under 80%.
The number is `fail_under` in `[tool.coverage.report]` in pyproject.toml.
Set it to about the project's current coverage, and raise it as the tests improve.
It stops coverage from slipping without anyone noticing.
Doctests count too, so a high number doesn't prove the important code is tested.

### Secret scanning

gitleaks looks for tokens, keys and passwords.
The pre-commit hook checks the files you are about to commit.
CI scans the full git history, so a secret committed with `--no-verify` is still found.
The first commit builds gitleaks from source. pre-commit downloads Go for it if Go is missing.
If gitleaks stops a commit, remove the secret from the file. Don't commit it and remove it later. It stays in the history.

### Workflow security

zizmor checks the GitHub Actions workflows for unsafe patterns.
The template follows its advice:

- Actions are pinned to commit SHAs, with the version in a comment. A tag like `@v7` can be moved by the action's owner. A SHA can't. Dependabot updates the SHA and the comment together.
- Checkout doesn't keep its GitHub token, except in the docs workflow, which needs it to push to the `gh-pages` branch.
- The publish workflow has no uv cache. A release must not build from a cache that other runs could have written.

### Dependabot

Dependabot opens weekly PRs for outdated GitHub Actions and packages in `uv.lock`.
It waits 7 days after a release before suggesting it.
A hijacked release is usually found and pulled within that time.
CI runs on each PR. Merge it when CI is green.

Dependabot doesn't update the gitleaks version.
Update it with `uv run pre-commit autoupdate`.
Then update `GITLEAKS_VERSION` and `GITLEAKS_SHA256` in `ci.yml` to match.
The checksum is in `gitleaks_<version>_checksums.txt` on the gitleaks release page.

## Private folder

`private/` is your own space in the project.
Only `private/README.md` is committed. Everything else in the folder stays out of git, including subfolders.
The README keeps the folder in every clone and explains it.

Use it for one-off scripts, notes, links to AI sessions and test data you can't commit.
Scripts there can import the package directly, because `uv sync` installs it into `.venv` in editable mode:

```bash
uv run python private/try_this.py
```

ruff, ty, pytest and cSpell skip the folder.
VS Code runs a script in its own folder, so output files land next to it, not in the project root.
It only exists on your machine, so put conclusions that matter to others in the repo.

## Integration tests

With `use_integration_tests=true`, `tests/integration` holds tests that call real services.
Plain `pytest` skips the folder.
The Integration workflow runs it, manually from the Actions tab and early every Monday morning.
Credentials come from GitHub secrets.
The workflow never runs on pull requests, so code from a fork can't reach the secrets.

To add a secret:

1. Add it under the repo's Settings → Secrets and variables → Actions.
2. Add an `env:` line for it in `.github/workflows/integration.yml`.
3. Read it with `os.environ` in the test. Skip the test when it's missing.

Never print a secret or anything derived from it in a test or workflow.

Run the integration tests locally:

```bash
RUN_INTEGRATION_TESTS=1 uv run pytest tests/integration --no-cov
```

## Spell checking

`cspell.config.yaml` holds the languages and the project's own words.
VS Code underlines unknown words when the Code Spell Checker extension is installed.

With `spell_languages=en,sv`, the project also gets:

- The Swedish dictionary in `cspell.config.yaml`. It needs the "Swedish - Code Spell Checker" extension, which VS Code recommends.
- VS Code settings that allow the quotes and dashes in Swedish texts: ‘ ’ “ ” –. Without them, VS Code highlights these as look-alike characters.

Use it for projects with Swedish APIs, field names or documentation.

## Release workflow

```bash
# bump version
uv run bump-my-version bump patch   # 0.1.0 → 0.1.1
uv run bump-my-version bump minor   # 0.1.0 → 0.2.0
uv run bump-my-version bump major   # 0.1.0 → 1.0.0

# regenerate changelog from conventional commits
uv run git-cliff -o CHANGELOG.md

# push the commit and the version tag
git push --follow-tags

# publish a GitHub release from the tag. This triggers the publish to PyPI.
gh release create v0.1.1 --generate-notes
```

### PyPI trusted publishing setup

In your PyPI project settings, add a trusted publisher:
- Owner:        `<github_username>`
- Repository:   `<project_slug>`
- Workflow:     `publish.yml`
- Environment:  `pypi`

No API tokens needed.

## Syncing with template updates (cruft)

A project created with cruft has a `.cruft.json`.
It records the template URL and the initi8 commit the project is on.

```bash
uvx cruft check    # see if the template has updates
uvx cruft update   # apply template updates as a diff
```

Cruft needs the full URL. It does not expand `gh:` shortcuts.
See [What's new](#whats-new) for what an update brings.
If a project already has a change by hand, answer `s` (skip) at the prompt.
That moves `.cruft.json` to the new commit without applying the diff.

## What's new

Newest first.
A generated project gets these changes with `uvx cruft update`.

### 2026-12-02 — private folder

- **`private/`** for one-off scripts and notes. Only its README is committed. See [Private folder](#private-folder).
- **VS Code runs a script in its own folder**, so output files land next to the script.

### 2026-12-02 — checks and security

- **ty** type checks in CI and pre-commit.
- **gitleaks** scans for secrets. Staged files on commit, full history in CI.
- **zizmor** lints the workflows. Its findings are fixed: actions pinned to SHAs, no kept checkout token, no cache in the publish workflow.
- **Coverage floor**: pytest fails under 80% coverage.
- **Dependabot cooldown**: 7 days before a new release is suggested.
- **uv cache** in CI, and outdated CI runs are cancelled.
- **setup-uv v10** installs Python. `actions/setup-python` is gone.
- New option **`use_integration_tests`**. See [Integration tests](#integration-tests).

### 2026-12-02 — Swedish spell checking

- New option **`spell_languages`**. See [Spell checking](#spell-checking).

### 2026-12-02 — Python 3.11, docstrings, doctests, Dependabot

- **Python 3.11+**. On 3.10, uv kept vulnerable versions of filelock and wcmatch, and pip-audit failed.
- **GitHub Actions v7**, and CI installs all extras.
- **Dependabot** for GitHub Actions and uv.
- **Google docstrings** enforced by ruff, with the `DOC` rules.
- **Doctests** run with pytest. Root `conftest.py` added.
- **Line length 140.**
- **VS Code**: recommended extensions, and ruff reads pyproject.toml first.
- **cSpell** config with the template's tool words.
- ruff and pre-commit lint the whole project, not only `src/` and `tests/`.

### 2026-12-01 — fixes

- pyproject.toml is rendered. It was copied with the `{{ }}` placeholders left in.
- `pytest-cov` added. `addopts` used `--cov` without it.
- New variable **`class_name`**. The class was named after the slug, which isn't a valid class name with `-`.
- Starter tests instead of an empty test file.
- The template's `.ruff.toml` is removed from generated projects. It turned linting off.

## Maintaining this template

When you change the template:

1. Generate a test project with each option on and off, and run `uv run pre-commit run --all-files` in it.
2. Update this README. Describe new tools in [Stack](#stack), new checks in [Checks](#checks-in-a-generated-project), and new options in [Variables](#variables).
3. Add an entry at the top of [What's new](#whats-new). Say what changed and why.
