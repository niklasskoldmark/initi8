# initi8

Cookiecutter template for Python packages — Niklas Sköldmark's canonical stack.

## Contents

<!-- TOC start: generated from [TOC]. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
  - [Create a new project](#create-a-new-project)
  - [Variables](#variables)
  - [First-time setup after generation](#first-time-setup-after-generation)
  - [Setup checklist](#setup-checklist)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
  - [PyPI trusted publishing setup](#pypi-trusted-publishing-setup)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
  - [Automatically, every week](#automatically-every-week)
  - [By hand](#by-hand)
  - [Template blocks](#template-blocks)
  - [Turning on an option](#turning-on-an-option)
- [What's new](#whats-new)
  - [Unreleased](#unreleased)
  - [v0.36.0 — 2026-12-02](#v0360--2026-12-02)
  - [v0.35.1 — 2026-12-02](#v0351--2026-12-02)
  - [v0.35.0 — 2026-12-02](#v0350--2026-12-02)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)
  - [Scripts for initi8](#scripts-for-initi8)
  - [Releasing initi8](#releasing-initi8)
  - [Checks for initi8 itself](#checks-for-initi8-itself)

</details>
<!-- TOC end -->

## Stack

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- **Stack**
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

| Role | Tool | What it does | Links |
|------|------|--------------|-------|
| Create and update | **cookiecutter** | Creates a new project by copying this template and filling in your answers, like the project name. | [Home](https://www.cookiecutter.io) · [Docs](https://cookiecutter.readthedocs.io) · [GitHub](https://github.com/cookiecutter/cookiecutter) |
|  | **cruft** | Wraps cookiecutter and remembers which template version a project came from, in `.cruft.json`. Later it brings template changes into the project. | [Docs](https://cruft.github.io/cruft/) · [GitHub](https://github.com/cruft/cruft) |
| Environment and build | **uv** | Installs Python, creates the virtual environment `.venv` and installs the packages the project needs. Runs the other tools with `uv run`. | [Docs](https://docs.astral.sh/uv/) · [GitHub](https://github.com/astral-sh/uv) · [Wikipedia: package manager](https://en.wikipedia.org/wiki/Package_manager) |
|  | **hatchling** | Packs the project into the files PyPI accepts: a wheel (`.whl`) that pip installs, and a source archive (`.tar.gz`). `uv build` calls it. You rarely touch it directly. | [Docs](https://hatch.pypa.io/latest/) · [GitHub](https://github.com/pypa/hatch) |
| Write code | **VS Code** | The editor. With the recommended extensions it shows ruff, ty and spelling problems as you type. | [Home](https://code.visualstudio.com) · [GitHub](https://github.com/microsoft/vscode) · [Wikipedia](https://en.wikipedia.org/wiki/Visual_Studio_Code) |
|  | **ruff** | Finds bugs and style problems (linting) and formats the code. 2-space indent, line length 140, Google-style docstrings. | [Docs](https://docs.astral.sh/ruff/) · [GitHub](https://github.com/astral-sh/ruff) · [Wikipedia: linting](https://en.wikipedia.org/wiki/Lint_(software)) |
|  | **ty** | Checks that types add up, e.g. that a function gets a number where it expects a number. | [Docs](https://docs.astral.sh/ty/) · [GitHub](https://github.com/astral-sh/ty) · [Wikipedia: type system](https://en.wikipedia.org/wiki/Type_system) |
|  | **httpx** (convention) | The HTTP client to use, instead of requests. ruff stops `import requests`. Not installed: add it with `uv add httpx` when the project needs HTTP. See [Conventions](#conventions). | [Docs](https://www.python-httpx.org) · [GitHub](https://github.com/encode/httpx) |
|  | **SQLModel** (convention) | For data the project stores in a database. One class is the table, the validation and the API schema. Not installed until a project needs it. | [Docs](https://sqlmodel.tiangolo.com) · [GitHub](https://github.com/fastapi/sqlmodel) · [Wikipedia: ORM](https://en.wikipedia.org/wiki/Object%E2%80%93relational_mapping) |
|  | **Pydantic** (convention) | For data at the edges: API payloads and files the project reads. pydantic-settings for configuration from the environment and `.env`. | [Docs](https://docs.pydantic.dev) · [GitHub](https://github.com/pydantic/pydantic) · [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) |
|  | **pydantic-settings** and **keyring** (optional) | Read settings and secrets from outside the project folder: environment variables, a file in `~/.config/`, or the system's keychain. With `use_settings=true`. See [Secrets](#secrets). | [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) · [keyring](https://github.com/jaraco/keyring) · [Wikipedia: keychain](https://en.wikipedia.org/wiki/Keychain_(software)) |
|  | **EditorConfig** | Tells any editor the basic file rules: 2-space indent, UTF-8, a newline at the end. VS Code reads it with the EditorConfig extension. JetBrains and many others read it by themselves. | [Home](https://editorconfig.org) · [GitHub](https://github.com/editorconfig/editorconfig) · [Wikipedia](https://en.wikipedia.org/wiki/EditorConfig) |
|  | **cSpell** | Spell checks code, comments and docs: in VS Code as you type, and with the cspell command in pre-commit and CI. English, or English and Swedish. See [Spell checking](#spell-checking). | [Home](https://cspell.org) · [GitHub](https://github.com/streetsidesoftware/cspell) |
|  | **AGENTS.md** and **ARCHITECTURE.md** | `AGENTS.md` tells coding assistants how to work: the commands, the code style, what a finished change includes, and what never to do. Claude Code, Codex, Copilot, Cursor and most others read it by themselves. `ARCHITECTURE.md` gives them, and you, the overview: purpose, parts, flows and decisions. See [Coding assistants](#coding-assistants). | [AGENTS.md](https://agents.md) · [GitHub](https://github.com/agentsmd/agents.md) · [ARCHITECTURE.md](https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html) |
|  | **GitHub Copilot** (optional) | Writes a commit message from your staged changes when you click the sparkle button in Source Control. With `copilot_commit_messages=true` it follows Conventional Commits. See [Commit messages](#commit-messages). | [Docs](https://docs.github.com/copilot) · [Wikipedia](https://en.wikipedia.org/wiki/GitHub_Copilot) |
| Test | **pytest** | Runs the tests in `tests/` and the examples in docstrings (doctests). | [Home](https://pytest.org) · [Docs](https://docs.pytest.org) · [GitHub](https://github.com/pytest-dev/pytest) · [Wikipedia](https://en.wikipedia.org/wiki/Pytest) |
|  | **pytest-cov** | Measures how much of the code the tests run (coverage). Fails under 80%. | [Docs](https://pytest-cov.readthedocs.io) · [GitHub](https://github.com/pytest-dev/pytest-cov) · [Wikipedia: code coverage](https://en.wikipedia.org/wiki/Code_coverage) |
| Security | **pip-audit** | Checks the installed packages against a list of known vulnerabilities. | [GitHub](https://github.com/pypa/pip-audit) |
|  | **deptry** | Checks that every package `src/` imports is declared in `pyproject.toml`, and that every declared package is used. See [Dependency check](#dependency-check). | [Docs](https://deptry.com) · [GitHub](https://github.com/fpgmaas/deptry) · [Wikipedia: dependency hell](https://en.wikipedia.org/wiki/Dependency_hell) |
|  | **import-linter** | Checks which modules may import which. Every project starts with one rule: no import cycles between the package's modules. ruff can't see this, since it reads one file at a time. See [Import rules](#import-rules). | [Docs](https://import-linter.readthedocs.io) · [GitHub](https://github.com/seddonym/import-linter) · [Wikipedia: circular dependency](https://en.wikipedia.org/wiki/Circular_dependency) |
|  | **gitleaks** | Finds tokens, keys and passwords before they are committed, and in all of git history. | [Home](https://gitleaks.io) · [GitHub](https://github.com/gitleaks/gitleaks) |
|  | **zizmor** | Finds unsafe patterns in the GitHub Actions workflows. In CI as annotations on the run. On public repos, the Code scanning workflow sends the findings to the Security tab, through the official zizmor-action. | [Docs](https://docs.zizmor.sh) · [GitHub](https://github.com/zizmorcore/zizmor) · [Action](https://github.com/zizmorcore/zizmor-action) |
| Automation | **pre-commit** | Runs the checks on your machine every time you commit. Stops the commit if one fails. Also checks the commit message. | [Home](https://pre-commit.com) · [GitHub](https://github.com/pre-commit/pre-commit) |
|  | **conventional-pre-commit** | Checks that a commit message follows Conventional Commits, like `feat: add a parser`. git-cliff needs that format. Runs as a pre-commit hook after you write the message, and in CI. See [Commit message check](#commit-message-check). | [GitHub](https://github.com/compilerla/conventional-pre-commit) · [Conventional Commits](https://www.conventionalcommits.org) |
|  | **GitHub Actions** | Runs the workflows in `.github/workflows/` on GitHub: CI, security, template updates, publishing and optional integration tests. | [Docs](https://docs.github.com/actions) · [Wikipedia](https://en.wikipedia.org/wiki/GitHub#GitHub_Actions) |
|  | **GitHub App** (optional) | Your own small App that lets the Template update workflow push template changes and open pull requests. Each run gets a token that lasts one hour. See [Automatically, every week](#automatically-every-week). | [Docs](https://docs.github.com/apps) · [Action](https://github.com/actions/create-github-app-token) |
|  | **Dependabot** | Opens a pull request every week when a package or a GitHub Action is outdated. | [Docs](https://docs.github.com/code-security/dependabot) · [GitHub](https://github.com/dependabot/dependabot-core) · [Wikipedia: software bot](https://en.wikipedia.org/wiki/Software_bot) |
|  | **Markdown TOC** (optional) | Turns `[TOC]` or `[[_TOC_]]` in a Markdown file into a table of contents, on GitHub only, with a small Contents box under every heading. A pre-commit hook and a workflow keep it up to date. With `markdown_toc=true`. See [Table of contents](#table-of-contents). | [Wikipedia: table of contents](https://en.wikipedia.org/wiki/Table_of_contents) |
|  | **Scripts** | `scripts/` runs the common jobs: every check, push and wait for CI, release, template update. Each stops at the first failing step and lists the steps it didn't run. See [Release workflow](#release-workflow) and [By hand](#by-hand). | [gh run watch](https://cli.github.com/manual/gh_run_watch) |
|  | **Dev container** (optional) | Runs the project in Docker: Debian, uv and the VS Code extensions, with only the project folder inside. VS Code's "Reopen in Container" and GitHub Codespaces use it. With `use_devcontainer=true`. See [Dev container](#dev-container). | [Spec](https://containers.dev) · [VS Code](https://code.visualstudio.com/docs/devcontainers/containers) · [CLI](https://github.com/devcontainers/cli) · [Wikipedia: OS-level virtualization](https://en.wikipedia.org/wiki/OS-level_virtualization) |
| Release | **bump-my-version** | Raises the version number in pyproject.toml and `__init__.py`, commits and tags it. | [Docs](https://callowayproject.github.io/bump-my-version/) · [GitHub](https://github.com/callowayproject/bump-my-version) · [Wikipedia: software versioning](https://en.wikipedia.org/wiki/Software_versioning) |
|  | **twine** | Checks the built package's metadata the way PyPI does, like whether the README renders. CI runs it on every push with `uvx`, so it isn't a dev dependency. | [Docs](https://twine.readthedocs.io) · [GitHub](https://github.com/pypa/twine) |
|  | **git-cliff** | Writes `CHANGELOG.md` from the commit messages. bump-my-version runs it, so the changelog is part of the release commit. | [Home](https://git-cliff.org) · [GitHub](https://github.com/orhun/git-cliff) · [Wikipedia: changelog](https://en.wikipedia.org/wiki/Changelog) |
|  | **PyPI** | The Python Package Index. Where `pip install` gets packages. The Publish workflow uploads releases there. | [Home](https://pypi.org) · [Docs](https://docs.pypi.org) · [Wikipedia](https://en.wikipedia.org/wiki/Python_Package_Index) |
| Docs (optional) | **mkdocs-material** | Builds a documentation website from Markdown files. With `use_mkdocs=true`. | [Docs](https://squidfunk.github.io/mkdocs-material/) · [GitHub](https://github.com/squidfunk/mkdocs-material) · [Wikipedia: MkDocs](https://en.wikipedia.org/wiki/MkDocs) |
|  | **Mermaid** | Draws the diagrams in this README from text. GitHub shows them as pictures. | [Docs](https://mermaid.js.org) · [GitHub](https://github.com/mermaid-js/mermaid) · [Wikipedia](https://en.wikipedia.org/wiki/Mermaid_(software)) |

## How it fits together

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- **How it fits together**
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

The diagrams that show how the parts work together are in [ARCHITECTURE.md](ARCHITECTURE.md):

- [The layers](ARCHITECTURE.md#the-layers): the template, the project, your machine and GitHub.
- [Which file configures which tool](ARCHITECTURE.md#which-file-configures-which-tool).
- [A project's lifetime](ARCHITECTURE.md#a-projects-lifetime): create, set up, write, commit, push and release.
- [What happens on a commit and a push](ARCHITECTURE.md#what-happens-on-a-commit-and-a-push).
- [How template updates reach a project](ARCHITECTURE.md#how-template-updates-reach-a-project).

## Usage

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- **Usage**
  - [Create a new project](#create-a-new-project)
  - [Variables](#variables)
  - [First-time setup after generation](#first-time-setup-after-generation)
  - [Setup checklist](#setup-checklist)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

### Create a new project

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
  - **Create a new project**
  - [Variables](#variables)
  - [First-time setup after generation](#first-time-setup-after-generation)
  - [Setup checklist](#setup-checklist)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

```bash
# with cruft (recommended — tracks template updates)
uvx cruft create --skip CHANGELOG.md --skip README.md --skip ARCHITECTURE.md --skip AGENTS.md --skip SETUP.md https://github.com/niklasskoldmark/initi8

# with cookiecutter
uvx cookiecutter https://github.com/niklasskoldmark/initi8
```

`--skip` tells cruft that a file belongs to the project. A later template update never touches it.

- `CHANGELOG.md`: the template only ships an empty starting changelog, and git-cliff writes the rest.
- `README.md`: the template writes a starting README, and after that it's yours. It starts with a CI badge and a license badge, and the usual sections: Features, Install, Usage, Configuration, Contributing, Security, Changelog and License. Fill in or remove the ones with placeholder text. What the template keeps up to date, like the scripts and the conventions, is in `CONTRIBUTING.md` instead.
- `ARCHITECTURE.md`: a skeleton to fill in. After that it describes your project, not the template.
- `AGENTS.md`: the template still keeps its marked blocks current. See [Template blocks](#template-blocks).
- `SETUP.md`: the project's own checklist, with your ticks in it. See [Setup checklist](#setup-checklist).

`scripts/new-project.sh` skips all five. For a project created without them, add the names to `"skip"` in its `.cruft.json`:

```json
"skip": ["AGENTS.md", "ARCHITECTURE.md", "CHANGELOG.md", "README.md", "SETUP.md"],
```

Add `AGENTS.md` only once the project has a version with the markers, from v0.34.0 on. Before that, the blocks have nothing to update.

### Variables

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
  - [Create a new project](#create-a-new-project)
  - **Variables**
  - [First-time setup after generation](#first-time-setup-after-generation)
  - [Setup checklist](#setup-checklist)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

| Variable                | Default               | Description                                                      |
|-------------------------|-----------------------|------------------------------------------------------------------|
| `project_slug`          | `mypackage`           | Project name: the PyPI name, the repo and the folder. Lowercase, hyphens allowed, like `my-package` |
| `package_name`          | from `project_slug`   | Import name: `src/<package_name>/` and `import <package_name>`. `my-package` → `my_package` |
| `class_name`            | from `package_name`   | Main class name, e.g. `my_package` → `MyPackage`                 |
| `project_description`   | `A short description` | One-line description                                             |
| `author_name`           | `Niklas Sköldmark`    | Author name for pyproject.toml and LICENSE                       |
| `github_username`       | `niklasskoldmark`     | GitHub username for URLs                                         |
| `python_requires`       | `>=3.11`              | Oldest Python version, in the form `>=3.N`. CI tests from there to the newest release, and the classifiers list the same versions. See [Python versions](#python-versions) |
| `initial_version`       | `0.1.0`               | Starting version                                                 |
| `license`               | `MIT`                 | Which license the project gets. See [License](#license) |
| `use_mkdocs`            | `false`               | Docs site with mkdocs-material, deployed to GitHub Pages         |
| `use_integration_tests` | `false`               | `tests/integration` and a workflow that runs it with secrets     |
| `spell_languages`       | `en`                  | `en,sv` adds the Swedish dictionary. See [Spell checking](#spell-checking) |
| `copilot_commit_messages` | `true`              | Instructions for Copilot's commit messages. See [Commit messages](#commit-messages) |
| `markdown_toc`          | `false`               | `true` adds the table of contents script, its hook and workflow, and a `[TOC]` in the README. See [Table of contents](#table-of-contents) |
| `use_devcontainer`      | `false`               | `true` adds `.devcontainer/`, so VS Code and Codespaces open the project in Docker. See [Dev container](#dev-container) |
| `use_settings`          | `false`               | `true` adds `settings.py`: settings and secrets read from outside the project folder. See [Secrets](#secrets) |

A pre-generation hook checks the answers before any file is written:

- `project_slug` is a valid PyPI name.
- `package_name` is a valid Python name, not a keyword like `import`, and not a standard library module like `json`. Such a name would shadow the standard library, or be shadowed by it. `test` and `tests` are blocked too, since they clash with the `tests/` folder.
- `class_name` is a valid Python name.
- `python_requires` has the form `>=3.N`, from 3.11 to the newest version initi8 knows.

A bad answer stops with a message that says what to change.

**Your own defaults.** cookiecutter and cruft read `~/.cookiecutterrc` on your machine. Answers there replace the template's defaults, for every project you create:

```yaml
default_context:
  author_name: "Your Name"
  github_username: "yourname"
  spell_languages: "en,sv"
  markdown_toc: "true"
  use_devcontainer: "true"
  use_settings: "true"
```

The template keeps neutral defaults for everyone else. You still see every question, with your answers filled in. `--no-input` takes them as they are.

### First-time setup after generation

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
  - [Create a new project](#create-a-new-project)
  - [Variables](#variables)
  - **First-time setup after generation**
  - [Setup checklist](#setup-checklist)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

```bash
cd <project_slug>
git init
uv sync --all-extras
uv run pre-commit install
git add .
git commit -m "chore: initial project from initi8 template"
```

Install the recommended VS Code extensions when VS Code asks. They are listed in `.vscode/extensions.json`.

Then put it on GitHub, and run the setup script. It does the one-time settings it can, and lists the rest. See [Setup checklist](#setup-checklist).

```bash
gh repo create <project_slug> --private --source . --remote origin
scripts/setup.sh
git push -u origin main
```

`scripts/new-project.sh` does all of this in one go.

If `pre-commit install` says "Cowardly refusing to install hooks with `core.hooksPath` set", your git sends all repos to one global hooks folder.
Instead of installing, let the global `pre-commit` hook hand over to the project's checks. Put this at the top of it:

```bash
if [ -f .pre-commit-config.yaml ]; then
  exec uv run pre-commit run --hook-stage pre-commit
fi
```

The commit message check needs a second global hook, a file named `commit-msg` in the same folder:

```bash
#!/bin/sh
if [ -f .pre-commit-config.yaml ] && grep -q "commit-msg" .pre-commit-config.yaml; then
  exec uv run pre-commit run --hook-stage commit-msg --commit-msg-filename "$1"
fi
```

Make it executable with `chmod +x`.
The `grep` matters. In a project made before the message check, every hook would otherwise run a second time when you write the message.

Find the folder with `git config --show-origin --get-all core.hooksPath`.

### Setup checklist

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
  - [Create a new project](#create-a-new-project)
  - [Variables](#variables)
  - [First-time setup after generation](#first-time-setup-after-generation)
  - **Setup checklist**
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Every new project needs a few one-time settings on GitHub, and a missing one breaks things quietly. `SETUP.md` lists the ones this project needs, built from your answers:

| Step | Why | `scripts/setup.sh` |
|------|-----|--------------------|
| Dependabot alerts | Warnings about vulnerable dependencies | Turns it on |
| Dependabot security updates | Pull requests that fix them | Turns it on |
| Private vulnerability reporting | The reporting link in `SECURITY.md` works. Public repos only | Turns it on |
| Secret scanning push protection | GitHub refuses a push with a token or key in it | Turns it on, where the plan allows it |
| CodeQL code scanning | GitHub's own analysis of the code for security bugs, beyond what ruff and pip-audit find | Turns on the default setup, where the plan allows it |
| A GitHub App or a token for template updates | The weekly update can open pull requests, not only issues | Checks for it. You create it, see [Automatically, every week](#automatically-every-week) |
| Auto-merge | Dependabot's and the template update's pull requests merge once CI passed. See [Auto-merge](#auto-merge) | Allows auto-merge and creates the ruleset, where the plan allows it |
| PyPI trusted publishing, unless Proprietary | Releases upload without a password | Creates the `pypi` environment. You add the publisher on pypi.org |
| GitHub Pages, with `use_mkdocs` | The docs site goes live | Turns it on once the Docs workflow made the `gh-pages` branch |
| Secrets for the integration tests, with `use_integration_tests` | The Integration workflow can reach the services | Nothing. Add them with `gh secret set` |

Each step is a line with a checkbox and an id, like `- [ ] **Dependabot alerts** (setup:dependabot-alerts): ...`.

- **`scripts/setup.sh`** runs `.github/scripts/setup_checklist.py apply`. It does the steps `gh` can do, checks every step it can, prints TRUE, FALSE, MANUAL or NOT AVAILABLE for each, ticks the boxes of the ones that are done, and commits `SETUP.md`. Run it again any time.
- **NOT AVAILABLE** means GitHub only offers the step for free on public repos: push protection and CodeQL. On a private repo they need a paid add-on. Close their issues as not planned, unless you buy it.
- **The Setup workflow** runs on every push that changes `SETUP.md`. It opens an issue labeled `setup` for each open step, and closes the issue when its box is ticked. Close an issue as not planned to skip a step. It isn't opened again.

`SETUP.md` works on any Git host: it's a Markdown checklist. The issues are GitHub's view of it, like the GitHub Release is a view of `docs/releases/`. Template updates skip `SETUP.md`, since your ticks are in it.

## Project layout

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- **Project layout**
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

A generated project looks like this. Optional parts depend on the [variables](#variables).

```text
mypackage/
├── pyproject.toml          metadata, dependencies and tool settings
├── uv.lock                 exact versions, written by uv
├── README.md               yours: template updates skip it
├── SETUP.md                the one-time GitHub settings, as a checklist
├── CONTRIBUTING.md         setup, scripts, conventions and releases, kept current by the template
├── AGENTS.md               instructions for coding assistants
├── ARCHITECTURE.md         purpose, parts, flows and decisions
├── LICENSE
├── SECURITY.md             how to report a vulnerability privately
├── CHANGELOG.md            written by git-cliff
├── src/
│   └── mypackage/          package_name: my-package becomes my_package here
│       ├── __init__.py     the public API and __version__
│       ├── core.py         the main code
│       ├── helpers.py      scratch space while the structure takes shape
│       ├── settings.py     optional: settings and secrets from outside the project
│       └── py.typed
├── tests/
│   ├── test_core.py        one test file per module
│   ├── test_init.py
│   ├── test_settings.py    optional, with settings.py
│   └── integration/        optional
├── docs/                   optional, with mkdocs
├── private/                your own files, kept out of git
├── scripts/                check, ship, release and template-update, with a README.md
├── .devcontainer/          optional: Dockerfile, devcontainer.json, post-create.sh
├── .env.example            optional: setting names for .env, never secrets
├── .github/rulesets/       branch rules that scripts/setup.sh creates on GitHub
├── .github/sync-files.toml files copied from other repos, empty by default
└── .github/, .vscode/ and the other tool settings
```

It follows the layout [Real Python recommends](https://realpython.com/ref/best-practices/project-layout/):

- **The `src/` layout.** The package lives in `src/`, not at the root. Tests then import the installed package, not files that happen to be next to them. A missing file in the package shows up in the tests, not after publishing.
- **Tests mirror the package.** `core.py` is tested in `tests/test_core.py`. A new module `parsing.py` gets `tests/test_parsing.py`.
- **A clean root.** Only files that describe or configure the project.
- **No catch-all module.** `helpers.py` is for the start of a project, before you know where things belong. Move each helper to a module named after what it does, like `parsing.py` or `storage.py`, as the structure grows. Keep `helpers.py` empty in a published version, or delete it.

The older [Hitchhiker's Guide to Python](https://docs.python-guide.org/writing/structure/) shows a flat layout with `setup.py`, `requirements.txt`, a `Makefile` and a `tests/context.py` path workaround.
That was standard before `pyproject.toml`. Here, `pyproject.toml` and `uv.lock` replace the first two, pre-commit runs the checks, and the `src/` layout with uv makes the path workaround unnecessary.
Its advice on code still holds: avoid circular imports, hidden coupling and global state. ruff checks some of that. The rest is in [TODO](#todo).

## Checks in a generated project

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- **Checks in a generated project**
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Every check runs in two places.
pre-commit runs it on your machine before each commit.
CI runs it on GitHub for every push and pull request to `main`, on every supported Python version: 3.11 to 3.15.
A new push to the same branch cancels the CI run that is still going.

**Documentation-only changes are quick.** CI's first job sorts the changed files:
- **Documentation:** anything in `docs/`, and Markdown files at the top level, like `README.md` and `CHANGELOG.md`.
- **Workflows:** anything under `.github/`.
- **Code:** everything else, Markdown files in other folders included.

When only documentation changed, the tests and the package check are skipped, and zizmor only runs when a workflow changed. The commit message check and the secret scan always run. Locally, the pytest hook skips commits that only touch documentation.
If a test reads a Markdown file at the top level, like a README example, move the file's pattern from documentation to code in the `changes` job in `ci.yml`, and in the pytest hook's `exclude`.

| Check            | Command                                 | Fails when                                                        |
|------------------|-----------------------------------------|-------------------------------------------------------------------|
| Lint             | `uv run ruff check`                     | Code breaks a ruff rule                                           |
| Format           | `uv run ruff format --check`            | Code is not formatted. Fix with `uv run ruff format`              |
| Types            | `uv run ty check`                       | Types don't add up                                                |
| Tests            | `uv run pytest`                         | A test or doctest fails, or coverage is under 80%                 |
| Vulnerabilities  | `uv run pip-audit`                      | A dependency has a known vulnerability. CI only                   |
| Secrets          | gitleaks                                | A token, key or password is in the commit                         |
| Workflows        | `uv run zizmor --offline .github`       | A workflow has an unsafe pattern                                  |
| Dependencies     | `uv run deptry src`                     | An import isn't declared in `pyproject.toml`, or a declared package isn't used |
| System files     | pre-commit hook `forbid-os-files`       | A `.DS_Store`, `._*`, `Thumbs.db` or similar file is in the commit |
| Import rules     | `uv run lint-imports`                   | A module imports another that imports it back, or another rule in `[tool.importlinter]` breaks |
| Spelling         | cspell                                  | A word isn't in the dictionaries or in `cspell.config.yaml`       |
| Commit messages  | conventional-pre-commit                 | A commit message or PR title isn't a Conventional Commit          |
| Package          | `uv build`, then `uvx twine check --strict dist/*` | The built package is broken, or misses `py.typed`. CI only |

Run all of them by hand with `uv run pre-commit run --all-files`, or with `scripts/check.sh`.

### Conventions

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - **Conventions**
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

A generated project's `CONTRIBUTING.md` has a Conventions section. It lists the choices made once, so they don't need deciding again:

- **HTTP:** httpx, not requests. The same API for sync and async code, and timeouts by default.
- **Stored data:** SQLModel. One class is the table, the validation and the API schema. SQLAlchemy is underneath for complex queries.
- **Data at the edges:** Pydantic for API payloads and files the project reads. pydantic-settings for configuration from the environment and `.env`.
- **Small internal values:** dataclasses, when nothing is stored or validated.

ruff enforces what it can, with its `banned-api` rule (TID251) in `pyproject.toml`. An `import requests` fails the lint, with the reason:

```toml
[tool.ruff.lint.flake8-tidy-imports.banned-api]
"requests".msg = "Use httpx: the same API, sync and async, with timeouts by default."
```

A project that really needs a banned package removes its line there, or adds `# noqa: TID251` on the one import. A new convention goes in both places: the README section, and a rule if ruff can check it.

### Docstrings

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - **Docstrings**
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Docstrings use the Google style, with `Args:`, `Returns:`, `Raises:` and `Examples:` sections.
ruff checks that the sections match the code.
A function that returns something needs `Returns:`.
A function that raises needs `Raises:`.

### Doctests

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - **Doctests**
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

The `Examples:` sections in docstrings run as tests.
pytest imports every module under `src/` to find them.
If a module needs an optional dependency that isn't installed, add its path to `collect_ignore` in `conftest.py`.

### Coverage floor

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - **Coverage floor**
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

pytest fails when total coverage is under 80%.
The number is `fail_under` in `[tool.coverage.report]` in pyproject.toml.
Set it to about the project's current coverage, and raise it as the tests improve.
It stops coverage from slipping without anyone noticing.
Doctests count too, so a high number doesn't prove the important code is tested.

### Secret scanning

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - **Secret scanning**
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

gitleaks looks for tokens, keys and passwords.
The pre-commit hook checks the files you are about to commit.
CI scans the full git history, so a secret committed with `--no-verify` is still found.
The first commit builds gitleaks from source. pre-commit downloads Go for it if Go is missing.
If gitleaks stops a commit, remove the secret from the file. Don't commit it and remove it later. It stays in the history.

### Workflow security

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - **Workflow security**
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

zizmor checks the GitHub Actions workflows for unsafe patterns.
Locally the pre-commit hook runs it. In CI it runs in a job of its own, and shows its findings as annotations on the run. A finding fails the job. That takes seconds.
On public repos, the Code scanning workflow also sends the findings to the Security tab, under Code scanning, where you can review and dismiss them. It runs the official [zizmor-action](https://github.com/zizmorcore/zizmor-action) after a push to main that changes a workflow, and every Monday. It's kept out of CI on purpose: GitHub takes about three minutes to process the upload, and CI, `scripts/ship.sh` and `scripts/release.sh` would wait for it every time.
The template follows its advice:

- Actions are pinned to commit SHAs, with the version in a comment. A tag like `@v7` can be moved by the action's owner. A SHA can't. Dependabot updates the SHA and the comment together.
- Checkout doesn't keep its GitHub token, except in the docs workflow, which needs it to push to the `gh-pages` branch.
- The publish workflow has no uv cache. A release must not build from a cache that other runs could have written.

### Dependabot

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - **Dependabot**
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Dependabot opens weekly PRs for outdated GitHub Actions, packages in `uv.lock` and pre-commit hooks.
It waits 7 days after a release before suggesting it.
A hijacked release is usually found and pulled within that time.
CI runs on each PR. Merge it when CI is green.

gitleaks needs one step by hand.
Dependabot raises its `rev` in `.pre-commit-config.yaml`. CI downloads its own gitleaks binary, pinned by version and checksum in `ci.yml`.
Only a person should vouch for a new checksum, so Dependabot doesn't touch it.
A CI step fails the Dependabot PR until the two versions match, and says what to do:

1. Find `gitleaks_<version>_checksums.txt` on the [gitleaks release page](https://github.com/gitleaks/gitleaks/releases).
2. Copy the line for `linux_x64.tar.gz`.
3. Set `GITLEAKS_VERSION` and `GITLEAKS_SHA256` in `ci.yml`, in both places, and push to the Dependabot branch.

### Auto-merge

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - **Auto-merge**
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Dependabot and the Template update workflow open pull requests every week. The Auto-merge workflow (`.github/workflows/auto-merge.yml`) merges them once CI is green, so you only look at the red ones.

- **What it merges:** pull requests by `dependabot[bot]`, and the `template-update` branch from the repo itself. Nothing from a fork, and nothing you opened.
- **When:** it turns on GitHub's auto-merge, with squash. GitHub merges once the required check **CI passed** is green. That's the last job in `ci.yml`. It needs every other job, so one check covers them all.
- **What it needs:** the auto-merge step in `SETUP.md`. `scripts/setup.sh` allows auto-merge in the repo, and creates the ruleset in `.github/rulesets/ci-passed.json`: the default branch requires CI passed. Admins bypass it, so `scripts/ship.sh` and `scripts/release.sh` still push to main.
- **Without it:** the workflow notes that auto-merge is off, and does nothing. Rulesets and auto-merge on a private repo need a paid plan.
- **Which token:** the template update merges as the GitHub App, if there is one. Dependabot's runs can't read the App's key, so they use the built-in token. A merge by the built-in token doesn't start the workflows on main, like Docs. The next push does.
- **Majors:** Dependabot's major updates merge too, if CI passes. To review them first, add `ignore` rules with `update-types: ["version-update:semver-major"]` in `.github/dependabot.yml`, or close the pull requests you want to look at.

It's `pull_request`, never `pull_request_target`, so a fork's pull request can't get write access through it.

### Import rules

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - **Import rules**
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

import-linter checks the imports between the package's own modules, from the rules in `[tool.importlinter]` in `pyproject.toml`. pre-commit runs it when a Python file changes, and CI on every Python version.

Every project starts with one rule, an `acyclic_siblings` contract: no import cycles. If `parsing.py` imports `models.py`, then `models.py` must not import `parsing.py`, not even through a third module. Cycles make modules impossible to understand, test or move one at a time, and they're the first thing both layout guides warn about. When the rule breaks, it names the import to remove.

A bigger project can add a layers contract, like interface above domain above persistence, so the lower layers never import the higher ones:

```toml
[[tool.importlinter.contracts]]
id = "layers"
name = "Interface, domain, persistence"
type = "layers"
layers = ["mypackage.interface", "mypackage.domain", "mypackage.persistence"]
```

### Git submodules

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - **Git submodules**
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Dependabot can keep git submodules up to date, but only with a `gitsubmodule` entry in `.github/dependabot.yml`. Without a `.gitmodules` file, that entry would fail every week, so the template ships it commented out, with a note above it.

The pre-commit hook "submodules in Dependabot" stops a commit that has a `.gitmodules` file while the entry is still commented out. Remove the `#` in front of its lines, and commit again.

### Dependency check

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - **Dependency check**
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

deptry compares the imports in `src/` with the dependencies in `pyproject.toml`. It finds three kinds of problem:

- **Missing**: `src/` imports a package that `pyproject.toml` doesn't declare. It works on your machine because something else installed it, and breaks for a user.
- **Unused**: `pyproject.toml` declares a package that nothing imports. Users install it for nothing.
- **Transitive**: `src/` imports a package that only comes in through another one. Like importing `sqlalchemy` when only `sqlmodel` is declared. If `sqlmodel` ever drops it, your package breaks.

Fix by adding or removing the dependency, with `uv add` or `uv remove`. For a false alarm, see deptry's [configuration](https://deptry.com/usage/#configuration) under `[tool.deptry]`.

### macOS and Windows files

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - **macOS and Windows files**
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Finder creates `.DS_Store` in every folder it opens. Copies to USB sticks and network drives create `._` files. Windows creates `Thumbs.db` and `desktop.ini`.
They must never reach git:

- `.gitignore` lists them, so `git add` skips them.
- The `forbid-os-files` pre-commit hook stops the commit if one is staged anyway, with `git add -f`, or because it was tracked before.

For every repo on your Mac, including ones not made from initi8, also list them in git's global ignore file, `~/.config/git/ignore`.

### Security policy

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - **Security policy**
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

`SECURITY.md` tells people how to report a vulnerability: privately, through GitHub, not in a public issue.
GitHub links to it from the repo's Security tab and from the new-issue page.

The link only works once private vulnerability reporting is on: Settings → Advanced Security, in the sidebar's "Security and quality" section → **Private vulnerability reporting**.
Reports then arrive as draft security advisories, visible only to you.
GitHub offers it for public repos only. In a private repo, the people who can see it are the ones who would report, so the file matters less there.

### Commit message check

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - **Commit message check**
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

git-cliff writes the changelog from the commit messages.
A message like "fixed stuff" doesn't fit any group, and leaves a gap in the changelog.
So every message is checked:

- **On your machine**, by conventional-pre-commit at pre-commit's `commit-msg` stage. It runs after you write the message, and stops the commit if the format is wrong. `uv run pre-commit install` installs it. With a global `core.hooksPath`, see [First-time setup](#first-time-setup-after-generation).
- **In CI**, by the `commits` job. It checks every new commit in a push or pull request, and the pull request title. With "Squash and merge", the title becomes the commit message on `main`. Merge commits are skipped.

Allowed types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore` and `revert`. A scope is optional, like `fix(parser): ...`. A `!` marks a breaking change, like `feat!: ...`.

Where each type ends up in `CHANGELOG.md`:

| Type | Changelog section |
|------|-------------------|
| any type with `!`, like `chore!: drop Python 3.11` | Breaking changes, always first |
| `feat` | Added |
| `fix` | Fixed |
| `refactor` | Changed |
| `perf` | Performance |
| `revert` | Reverted |
| `docs` | Documentation |
| `build` | Build |
| `chore`, `ci`, `test`, `style` | left out |

Dependabot's messages pass too. It writes `ci(deps): bump ...` for actions and `chore(deps): bump ...` for packages.

To fix a bad message:
- the last commit: `git commit --amend`;
- an older one: `git rebase -i`, and mark it `reword`;
- a pull request title: edit it on GitHub, then push again or re-run the job. Editing the title alone doesn't start CI.

### Package check

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - **Package check**
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Tests run against the code in `src/`. A release ships the built wheel instead.
A file can be in `src/` but missing from the wheel, or the README can fail to render on PyPI.
The tests wouldn't notice. So the `package` job in CI does what a release does, on every push:

1. `uv build` makes the wheel and the source archive, like the Publish workflow.
2. `twine check --strict` checks the metadata the way PyPI does.
3. It checks that `py.typed` is in the wheel.
4. It installs only the wheel in a clean environment, with no `src/` and no dev tools, and imports the package.

A broken package then fails on the push that broke it, not at the release.

### Python versions

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - **Python versions**
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

CI tests every Python version from `python_requires` up to the newest release. With the default `>=3.11`, that is 3.11, 3.12, 3.13, 3.14 and 3.15. With `>=3.13`, it is 3.13 to 3.15.
One failing version doesn't cancel the others, so you see which versions break.
The classifiers in `pyproject.toml` list the same versions. PyPI shows them on the package page.
The workflows that need only one Python version use the newest. The package check uses the oldest.

The newest version is `_python_newest` in initi8's `cookiecutter.json`. The leading `_` means cookiecutter never asks for it.
When a new Python version comes out, change it there. The next template update adds the version to every project's CI and classifiers.

### Typed package

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - **Typed package**
  - [Editor settings](#editor-settings)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

The package ships an empty `py.typed` file, with the classifier `Typing :: Typed`.
It tells other projects' type checkers, like ty, mypy and pyright, to use this package's type hints.
Without it, they treat everything from the package as unknown.
hatchling puts it in the wheel by itself.

### Editor settings

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Conventions](#conventions)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Auto-merge](#auto-merge)
  - [Import rules](#import-rules)
  - [Git submodules](#git-submodules)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - **Editor settings**
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

`.editorconfig` sets the basics for every file: UTF-8, Unix line endings, a newline at the end, no trailing spaces, and 2-space indent.
ruff checks the Python files anyway. EditorConfig makes editors start out right in YAML, JSON, TOML and Markdown too.
Markdown keeps trailing spaces, since two spaces at the end of a line are a line break there.

## Dev container

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- **Dev container**
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

With `use_devcontainer=true`, a project gets `.devcontainer/`. VS Code and GitHub Codespaces can then run the project inside a Docker container instead of on your Mac.

- **What's inside:** Debian 13 with git, a user named `vscode`, and uv. uv installs the Python version `pyproject.toml` asks for on the first sync. VS Code installs the same extensions as in `.vscode/extensions.json` inside the container.
- **What it can see:** only the project folder. Not your home folder, not `~/.config`, not your other projects. That makes it a boundary for coding agents: a command the agent runs in the container can't read what isn't in it.
- **What it still shares:** VS Code forwards your git sign-in and SSH agent into the container, so you can push from it. An agent in there can push too. Your `~/.gitconfig` is copied in.

**To open it:** install Docker Desktop and VS Code's Dev Containers extension. Open the project, then run **Dev Containers: Reopen in Container** from the command palette. The first time takes a few minutes. After that it opens in seconds. On GitHub: **Code → Codespaces → Create codespace**.

**How it fits with the `.venv` on your Mac:** the container gets its own `.venv`, as a Docker volume on top of the project's. Your Mac's `.venv` has macOS programs in it, which can't run in Linux. So each side keeps its own, and neither breaks the other.

**Git hooks:** a project cloned on your Mac keeps its hooks. In the container they find pre-commit in the container's `.venv`. A fresh clone, like in Codespaces, gets them installed by `.devcontainer/post-create.sh`. With a global `core.hooksPath`, the hooks folder is on your Mac, not in the container. Commits made in the container then skip the checks, and the setup says so. Run `scripts/check.sh` before you push.

Dependabot keeps the two images in the `Dockerfile` up to date: the Debian base and uv. The setting changes nothing in CI. The project's workflows run as before.

| File | What it does |
|------|--------------|
| `.devcontainer/Dockerfile` | The image: the devcontainers Debian base, with uv copied in from Astral's image |
| `.devcontainer/devcontainer.json` | How VS Code runs it: the user, the `.venv` volume, the extensions, and what to run once it's created |
| `.devcontainer/post-create.sh` | Runs once, when the container is created: `uv sync --all-extras`, and the git hooks if there are none |

To add a dev container to an existing project:

```bash
scripts/template-update.sh --enable use_devcontainer
```

See [Turning on an option](#turning-on-an-option).

## Coding assistants

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- **Coding assistants**
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Every project gets an `AGENTS.md` and an `ARCHITECTURE.md`.

`ARCHITECTURE.md` is the overview, for people and assistants alike: what the project is for, a diagram and a code map of its parts, how data moves through them, the decisions behind them, and references to the standards it follows. A task tells an assistant what to change. This file tells it what the change has to fit into. It starts as a skeleton with a starter diagram. Fill it in as the project grows, together with the assistants.

It also keeps two lists. **Lessons learned:** mistakes that got past the checks once, with what to do instead. A lesson that a test can catch becomes a test. The rest go in the list, so the next assistant reads them before it repeats them. **Cleanup candidates:** duplicates and drift noticed along the way, for a cleanup pass of their own.

`AGENTS.md` tells a coding assistant how to work on the project:

- the folders, and the commands that check a change;
- the code style: 2-space indent, short sentences, Google docstrings, Conventional Commits;
- to use the standard library or a maintained package before writing code of its own;
- a working style, against the mistakes assistants often make:
  - read `ARCHITECTURE.md` first, and fit in with the names and patterns already there;
  - change only what the task needs, and keep one way to do each thing, deleting what it replaces;
  - a test for every behavior a task asks for, so the next change knows what earlier tasks required. Never delete or weaken a test to make a change pass;
  - readable code over clever code;
  - document briefly, with a short `README.md` per folder;
  - one commit per topic: a new feature and a fix to an old one are two commits, each with its own message;
  - note cleanup candidates instead of fixing them mid-task, and suggest a cleanup pass over the whole project now and then;
- what a finished change includes: tests, docstrings, the README, its diagrams, and the comments at the top of each file;
- which files came from the template, and why to change them in initi8 instead;
- boundaries in three levels: what to always do, what to ask about first, like a new dependency or moving files, and what never to do.

The shape follows what works in practice. GitHub's study of over 2,500 `AGENTS.md` files found the useful ones cover commands, testing, project structure, code style, git workflow and boundaries. Specific rules, short tables and numbered checklists work. Vague advice like "write clean code" doesn't. The file stays near 100 lines, so assistants read all of it.

[AGENTS.md](https://agents.md) is an open format that most assistants read by themselves: Codex, Cursor, GitHub Copilot's coding agent, Zed, Windsurf and others. Claude Code reads it too, when the project has no `CLAUDE.md`. Gemini CLI needs a setting: `"context": {"fileName": ["AGENTS.md"]}` in its `settings.json`.

The template's part of the file updates with the template. Add what's specific to your project under **Project notes** at the end, where template updates rarely reach.

initi8 has its own `AGENTS.md` at the root, for work on the template. Its checklist is longer: options, the CI matrix, the shared script copies, every diagram, and the release notes. Things that fall behind quietly, because no check fails when they're missing.

## Secrets

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- **Secrets**
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Keys, tokens, passwords and certificates live **outside the project folder**. A coding assistant can read anything inside it, whatever the ignore files and instructions say. Outside is the only place it can't reach by accident. In the dev container, it can't reach it at all.

`.env` in the project holds only names, URLs and paths. It's kept out of git anyway. `.env.example` is the shared starting point.

With `use_settings=true`, a project gets `src/<package_name>/settings.py`: a `Settings` class built on [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/). Each setting comes from the first place that has it:

```mermaid
flowchart LR
  init("1. Settings(...)<br>in tests"):::tool
  env("2. environment variables<br>MY_PACKAGE_API_TOKEN"):::tool
  dotenv[".env<br>3. names, URLs, paths"]:::file
  files["~/.config/my-package/secrets/<br>4. one file per setting"]:::file
  chain{{"5. the system's keychain<br>through keyring"}}:::service
  settings("Settings"):::tool

  init --> settings
  env --> settings
  dotenv --> settings
  files --> settings
  chain --> settings

  classDef tool fill:#dbeafe,stroke:#1e40af,color:#0b1220
  classDef file fill:#fef9c3,stroke:#a16207,color:#0b1220
  classDef service fill:#dcfce7,stroke:#15803d,color:#0b1220
```

A secret is typed `SecretStr`, so it shows as `**********` in logs and error messages. Call `.get_secret_value()` where it's used.

To store a secret in the keychain, which keyring reads on macOS, Windows and Linux:

```bash
uvx keyring set my-package api_token
```

**Other password managers and secret stores.** There are three ways in, from no code to a little:

| The store | How it connects | Code to change |
|-----------|-----------------|----------------|
| Can start a program with secrets as environment variables: 1Password (`op run`), Bitwarden (`bws run`), Doppler, Infisical, sops | `op run --env-file .env -- uv run <your command>`. In `.env`, a value can then be a reference, like `op://vault/item/field`, which `op run` swaps for the secret | None |
| Has a keyring backend | Install the backend package. keyring finds it by itself | None |
| Neither, or a cloud store | A source class next to `KeyringSource` in `settings.py`, added in `settings_customise_sources`. pydantic-settings already has sources for AWS Secrets Manager, Azure Key Vault and Google Secret Manager | A few lines |

The tests never touch your real keychain or secret files. They replace both, and check the order of the sources.

To add it to an existing project:

```bash
scripts/template-update.sh --enable use_settings
```

See [Turning on an option](#turning-on-an-option).

## Private folder

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- **Private folder**
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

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

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- **Integration tests**
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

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

## File sync

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- **File sync**
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Some files are copies from another repo, like test data from an upstream mirror. The **File sync** workflow (`.github/workflows/file-sync.yml`) keeps them up to date. It runs every Monday, or by hand from the Actions tab.

List the copies in `.github/sync-files.toml`. It's empty in a new project, so the workflow does nothing until you add one:

```toml
[[file]]
repo = "me/spar-upstream"         # the repo to copy from
path = "testdata"                 # a file or a folder in that repo
to = "tests/data"                 # where it goes here. Default: the same path
ref = "main"                      # a branch, tag or commit. Default: the repo's default branch
```

- **When a copy changed,** it opens a pull request on the branch `file-sync`, or updates the open one. CI runs on it. It's not auto-merged: a change from another repo is worth a look.
- **It only adds and changes files.** A file removed from a source folder stays here until you delete it.
- **A target must be inside the project.** `..`, an absolute path or `.git/` stops the run with a message.
- **Public repos** work with the built-in token.
- **A private repo** needs the GitHub App for template updates, installed on that repo too. The workflow reads the sources with an App token that can only read. It pushes the branch with a second token, for this repo only.
- `.github/scripts/sync_files.py` does the copying, with `gh api`. Run it locally with `python3 .github/scripts/sync_files.py`, to try a new entry.

## Spell checking

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- **Spell checking**
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

`cspell.config.yaml` holds the languages and the project's own words. It's checked in three places, with the same list:

- **VS Code** underlines unknown words when the Code Spell Checker extension is installed.
- **pre-commit** checks the files in each commit. pre-commit installs Node.js for it the first time.
- **CI** checks every text file, in a `spelling` job, also for documentation-only changes.

A real word that's flagged belongs in `words:` in `cspell.config.yaml`. VS Code's quick fix "Add to config" puts it there, but it also rewrites the file, sorted and without its comments. Adding the word by hand keeps the file readable. A word that's flagged by mistake in a quoted text, like a typo in an authority's API, goes in `ignoreWords:`.

The command line needs its dictionaries installed next to it, where VS Code gets them from extensions. `.github/cspell-cli.yaml` adds the Swedish one for the command, and imports `cspell.config.yaml` for everything else.

With `spell_languages=en,sv`, the project also gets:

- The Swedish dictionary in `cspell.config.yaml`. In VS Code it needs the "Swedish - Code Spell Checker" extension, which VS Code recommends. pre-commit and CI install it themselves.
- VS Code settings that allow the quotes and dashes in Swedish texts: ‘ ’ “ ” –. Without them, VS Code highlights these as look-alike characters.

Use it for projects with Swedish APIs, field names or documentation.

## License

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- **License**
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

initi8 itself is under the MIT license. See [LICENSE](LICENSE). You may copy it, change it and use it for your own template.
The projects it generates get the license you pick, below.

The `license` choice decides three things:

- `LICENSE`: the full license text, from [choosealicense.com](https://choosealicense.com).
- `license` in pyproject.toml: the license's SPDX id, which PyPI shows on the project page.
- For Proprietary only: the classifier `Private :: Do Not Upload`, so PyPI rejects an upload made by mistake.

The choices, from most to least permissive: MIT, Apache-2.0, BSD-3-Clause, MPL-2.0, GPL-3.0-or-later, EUPL-1.2 and Proprietary.

Which one to pick, and the pros and cons of each, are in the template's [licenses folder](%7B%7Bcookiecutter.project_slug%7D%7D/licenses/README.md), next to the license texts. The license question links to this section when you create a project, and each answer has a one-line summary with its main trade-off. `scripts/new-project.sh` also shows the path to the guide in your clone, before the questions.
The folder never reaches a project: the post-generation hook copies the chosen text to `LICENSE`, and removes the rest.
This table is a summary, not legal advice. For work code, check your organization's policy first.

## Table of contents

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- **Table of contents**
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Optional: `markdown_toc=true` adds it to a project. The default is `false`. To get it in all your own projects, set it in `~/.cookiecutterrc`. See [Variables](#variables).
For an existing project, add `"markdown_toc": "true"` to the `context` in its `.cruft.json` before the next template update. Otherwise the update removes it.

GitHub doesn't render `[TOC]` or `[[_TOC_]]`. GitLab, Bitbucket and others do.
So on GitHub, `.github/scripts/markdown_toc.py` turns the tag into a list of links to the headings:

1. Write `[TOC]` or `[[_TOC_]]` where the list should go: on a line of its own, or at the end of a heading, like `## Usage [TOC]`.
2. Commit. The pre-commit hook replaces the tag with the list, between two comments, and stops the commit.
   The list is in a collapsible box: readers click **Contents** to open it. Add the file again and commit, like after a ruff format fix.
3. Later commits rewrite only what is between the comments. The list follows the headings and never grows.

The **Markdown TOC** workflow does the same on every push to `main` that changes a `.md` file.
That covers files edited on GitHub's website. It commits the new list, so pull before you continue locally.
If `main` only accepts pull requests, the workflow can't push. The pre-commit hook still works.

Good to know:

- The list covers `##` and `###` headings. Change it with `--min-level` and `--max-level`.
- Without `--details` in the hook and the workflow, the list is always open.
- A README can't have a list that stays on screen while you scroll. GitHub removes CSS and scripts from Markdown. For that, use the outline button at the top right of the README, or a docs site.
- The heading of the section that holds the list is left out of it.
- Headings in code blocks don't count, like `# comment` in a bash example.
- Moving to GitLab or Bitbucket? `python .github/scripts/markdown_toc.py --restore *.md` turns the lists back into the tags those platforms render.
- Outside GitHub the hook does nothing. The tags stay for the platform to render.

This README uses it too: its Contents list is generated.

Every heading in a file with a tag also gets a small collapsed **Contents** box.
Open it to see the main sections, and the subsections of the one you are in, with your place in bold.
So a reader far down the page can jump anywhere without scrolling back to the top.
That is `--sections`, on in the hook and the workflow. A README can't have a list that floats beside the text, so this is the closest thing.

Good to know about the boxes:

- Only one box is open at a time. All boxes share the name `toc`, so opening one closes the others. Browsers support this since 2024. If GitHub ever drops the attribute, the boxes still work, they just stay open until closed.
- They are rebuilt from the headings on every run, like the main list. Remove the tag and they disappear.
- They make the raw file much longer. On the rendered page each box is one line until it is opened.
- You can still put extra tags under headings for a full list there. A tag at the end of a heading, like `## Usage [TOC]`, moves to its own line under the heading.

## Commit messages

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- **Commit messages**
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

git-cliff builds `CHANGELOG.md` from the commit messages, so they follow [Conventional Commits](https://www.conventionalcommits.org): `feat: ...`, `fix: ...`, `docs: ...` and so on.

With `copilot_commit_messages=true`, VS Code can write them for you:

1. Stage your changes in Source Control.
2. Click the sparkle button in the commit message box.
3. Read the suggestion and edit it. Copilot sees what changed, but not always why.

The instructions are in `.vscode/settings.json` under `github.copilot.chat.commitMessageGeneration.instructions`.
They ask for a Conventional Commits summary line, short bullets that say why, and no trailers.
Change them there if your project wants another style.
It needs a GitHub Copilot subscription and the Copilot Chat extension, which VS Code recommends.

## Release workflow

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- **Release workflow**
  - [PyPI trusted publishing setup](#pypi-trusted-publishing-setup)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

```bash
scripts/release.sh patch
```

The script checks that you're on `main` with nothing uncommitted, pushes, and waits for CI. Then it runs the two release commands, waits for the Release workflow, and stops at the first step that fails. The same commands by hand:

```bash
uv run bump-my-version bump patch
git push --follow-tags
```

1. `bump-my-version bump` raises the version: `patch` for 0.1.0 → 0.1.1, `minor` for 0.2.0, `major` for 1.0.0. Before it commits, it runs its `pre_commit_hooks` from `pyproject.toml`:
   - `uv lock`, so `uv.lock` has the new version;
   - `git-cliff --tag v<new version>`, so `CHANGELOG.md` gets a section for this release;
   - `git add` for both files.
   Then it commits everything as `chore(release): v<new version>`, and tags the commit.
2. `git push --follow-tags` pushes the commit and the tag. The tag push starts two workflows:
   - **Release** creates the GitHub release. Its notes are git-cliff's section for that tag, the same as in `CHANGELOG.md`.
   - **Publish** builds the package, runs the tests, and uploads it to PyPI.

The tagged commit holds its own changelog entry. `git checkout v0.1.1` shows the changelog as it was at that release.
The release commit is a `chore`, so it passes the commit message check and doesn't show up in the changelog itself.

### PyPI trusted publishing setup

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
  - **PyPI trusted publishing setup**
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

In your PyPI project settings, add a trusted publisher:
- Owner:        `<github_username>`
- Repository:   `<project_slug>`
- Workflow:     `publish.yml`
- Environment:  `pypi`

No API tokens needed.

## Staying in sync with the template

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- **Staying in sync with the template**
  - [Automatically, every week](#automatically-every-week)
  - [By hand](#by-hand)
  - [Template blocks](#template-blocks)
  - [Turning on an option](#turning-on-an-option)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

A project created with cruft has a `.cruft.json`.
It records the template's URL, the initi8 commit the project is on, and your answers to the variables.
cruft compares that commit with the newest one in initi8, and turns the difference into a change in your project.

### Automatically, every week

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
  - **Automatically, every week**
  - [By hand](#by-hand)
  - [Template blocks](#template-blocks)
  - [Turning on an option](#turning-on-an-option)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

The **Template update** workflow (`.github/workflows/template-update.yml`) runs every Monday.
It looks for the newest initi8 release, a tag like `v0.21.0`.
Work on initi8 between releases doesn't reach projects. A template without tags: the workflow uses its newest commit instead.
If the project isn't on the newest release yet, what happens next depends on the credentials it finds:

| Set up | What the workflow does |
|--------|------------------------|
| Nothing | Opens an issue, "Template update to initi8 v0.21.0", with the commands to run the update by hand. The issue closes by itself once the project is on that release |
| A token: the secret `TEMPLATE_UPDATE_TOKEN` | Runs `cruft update` on the branch `template-update`, pushes it and opens a pull request. CI starts by itself. With [auto-merge](#auto-merge) set up, it merges once CI passed |
| A GitHub App: the variable `TEMPLATE_UPDATE_APP_CLIENT_ID` and the secret `TEMPLATE_UPDATE_APP_KEY` | The same as with a token, as the App. Each run gets a token that lasts one hour |

Why not the workflow's own token? GitHub's built-in token may never change files in `.github/workflows/`. No setting changes that: it stops a workflow from rewriting workflows, itself included. Most template releases touch a workflow, so an update pushed with it would be refused.

**The GitHub App** is the better choice. Nothing expires, and nothing is tied to your personal account. Create it once, and install it on every project. The script does it, in each project:

```bash
scripts/github-app.sh
```

- **The first time,** it opens GitHub's page for a new App, with the name and the permissions filled in: Contents, Pull requests, Workflows and Issues, read and write. The webhook is off, and only your account can install it. You click **Create GitHub App**. GitHub sends a code back to a small web server the script runs on your computer, at 127.0.0.1. The script swaps the code for the App's client ID and private key, with `gh`.
- **It keeps them** in `~/.config/initi8/github-app/`, readable only by you, outside every project. So your next project reuses the same App. The key is never printed.
- **Every time,** it stores the client ID as the variable `TEMPLATE_UPDATE_APP_CLIENT_ID` and the key as the secret `TEMPLATE_UPDATE_APP_KEY` in the repo, and opens the page where you install the App on it.

Options: `--name` for another name than `<owner>-template-updates`, `--org` to create it for an organization, and `--new` for a second App. This is GitHub's [App manifest flow](https://docs.github.com/en/apps/sharing-github-apps/registering-a-github-app-from-a-manifest). It must finish within an hour, which the script does in one go.

The same by hand:

1. On GitHub: your profile picture → **Settings** → **Developer settings** → **GitHub Apps** → **New GitHub App**.
2. **GitHub App name**: something unique, like `yourname-template-updates`. **Homepage URL**: your initi8 fork, or any of your repos.
3. **Webhook**: untick **Active**. The App only acts when a workflow asks it to.
4. **Repository permissions**: **Contents**, **Pull requests** and **Workflows**, each set to **Read and write**. Leave the rest at **No access**.
5. **Where can this GitHub App be installed?**: **Only on this account**. Click **Create GitHub App**.
6. On the App's page, copy the **Client ID**. Further down, click **Generate a private key**. It downloads a `.pem` file.
7. In the left menu, click **Install App**, and install it on the repos that should get template updates. Add more repos later the same way.
8. In each of those repos, store the two values:

   ```bash
   gh variable set TEMPLATE_UPDATE_APP_CLIENT_ID --body "Iv23li..."
   gh secret set TEMPLATE_UPDATE_APP_KEY < ~/Downloads/yourname-template-updates.*.private-key.pem
   ```

9. Keep the `.pem` file in a password manager, and delete it from Downloads. You can always generate a new key on the App's page.

The workflow asks for a token with only Contents, Pull requests and Workflows, even if the App gets more permissions later.

**A token instead** takes five minutes, but it expires and acts as you:

1. Profile picture → **Settings** → **Developer settings** → **Personal access tokens** → **Fine-grained tokens** → **Generate new token**.
2. **Repository access**: **Only select repositories**, and pick the projects. **Permissions**: **Contents**, **Pull requests** and **Workflows**, each **Read and write**. Pick an expiry date.
3. Store it in each project: `gh secret set TEMPLATE_UPDATE_TOKEN`, and paste it at the prompt.

Renew it before it expires. After that, the workflow falls back to opening issues.

Good to know:

- If cruft can't merge a part, the pull request lists the files. A `.rej` file holds the part that didn't fit. A file with conflict markers has both versions in it. Check out the branch, fix them, delete the `.rej` files and push.
- If the branch `template-update` already exists, the workflow does nothing. Merge or close the open pull request first, and delete the branch.
- A manual run and the Monday run never run at the same time. The second one waits for the first.
- initi8's Release workflow can start it right after a release, for every project the App is installed on. See [Releasing initi8](#releasing-initi8).
- `CHANGELOG.md` is never touched, if the project was created with `--skip CHANGELOG.md`. For an older project, add `"skip": ["CHANGELOG.md"]` to `.cruft.json` once, at the top level next to `"template"`.
- A new template variable gets its default value. If you want another value, update by hand with `--variables-to-update`, as below.

### By hand

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
  - [Automatically, every week](#automatically-every-week)
  - **By hand**
  - [Template blocks](#template-blocks)
  - [Turning on an option](#turning-on-an-option)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

The quickest way is the project's own script:

```bash
scripts/template-update.sh
```

It finds the newest initi8 release, runs `cruft update` on a new branch `template-update`, and stops if a file didn't merge, with a list of them. Fix those, then run `scripts/template-update.sh --continue`. That runs the checks, commits, pushes, opens the pull request, waits for CI on it, squash-merges it and deletes the branch.

The same steps by hand:

```bash
git switch -c template-update
uvx cruft check --checkout v0.23.0
GIT_PAGER=cat uvx cruft update --checkout v0.23.0
```

Use the newest release, from initi8's [tags](https://github.com/niklasskoldmark/initi8/tags) or [CHANGELOG.md](CHANGELOG.md).
Without `--checkout`, cruft uses the version it used last time, or initi8's newest commit if it never had one.

At the prompt, `v` shows the changes, `y` applies them, `s` skips them but marks the project as up to date, and `n` cancels.

To give a variable a value other than its default, for example one that is new in the template:

```bash
uvx cruft update --variables-to-update '{"spell_languages": "en,sv"}'
```

For an option that is `true` or `false`, the script does it in one go. See below.

Then look for `.rej` files, run the checks and commit:

```bash
find . -name "*.rej" -not -path "./.venv/*"
uv run pre-commit run --all-files
```

Good to know:

- cruft needs the full URL. It does not expand `gh:` shortcuts.
- `uvx cruft diff` doesn't preview an update. It shows how your project differs from the template version it is on now.
- See [What's new](#whats-new) for what an update brings, and why.

### Template blocks

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
  - [Automatically, every week](#automatically-every-week)
  - [By hand](#by-hand)
  - **Template blocks**
  - [Turning on an option](#turning-on-an-option)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

A file can be the project's own and still have parts the template keeps current. In `AGENTS.md`, the template's sections are marked:

```markdown
<!-- initi8:begin working-style -->
## Working style
...
<!-- initi8:end working-style -->
```

The file is on the project's skip list, so cruft never merges it. Instead, after each update, `.github/scripts/template_blocks.py` renders the template with the project's answers, and replaces only the text inside each marked block:

- Text outside the blocks is never changed. Write your own under Project notes, or anywhere between blocks.
- A block that is new in the template is added after the block before it.
- A block the template no longer has is kept, and the script says so.
- To keep a block as your own, replace its two markers with one line: `<!-- initi8:own working-style -->`. Updates then leave it alone.

`scripts/template-update.sh` and the weekly Template update workflow both run it. GitHub doesn't show the markers, since they're HTML comments.

### Turning on an option

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
  - [Automatically, every week](#automatically-every-week)
  - [By hand](#by-hand)
  - [Template blocks](#template-blocks)
  - **Turning on an option**
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

An option you didn't pick when the project was created can be turned on later, as a pull request of its own:

```bash
scripts/template-update.sh --enable use_settings
```

It stays on the project's current initi8 release, so the pull request holds only that option's files. It works on a branch named `enable-<option>`: cruft renders the template with the option on, and applies the difference. Then it runs the checks, opens the pull request, waits for CI and merges, like a template update. If a file doesn't merge, it stops and lists it. Fix it, then run `scripts/template-update.sh --continue`.

The options you can turn on: `use_mkdocs`, `use_integration_tests`, `markdown_toc`, `use_devcontainer` and `use_settings`. See [Variables](#variables). If nothing changes, the option was already on, or the project's release doesn't have it yet. Update first, then.

## What's new

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- **What's new**
  - [Unreleased](#unreleased)
  - [v0.36.0 — 2026-12-02](#v0360--2026-12-02)
  - [v0.35.1 — 2026-12-02](#v0351--2026-12-02)
  - [v0.35.0 — 2026-12-02](#v0350--2026-12-02)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

What a change means for your project, and what to do about it. Newest first.
A project gets a release through the Template update workflow, or by hand with `uvx cruft update`.

<!-- releases start: generated from docs/releases/. Edit those files, not this block. -->
### Unreleased

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - **Unreleased**
  - [v0.36.0 — 2026-12-02](#v0360--2026-12-02)
  - [v0.35.1 — 2026-12-02](#v0351--2026-12-02)
  - [v0.35.0 — 2026-12-02](#v0350--2026-12-02)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

#### Fixes

- The spelling hook prints only the words it doesn't know, not a summary for every batch of files.
- `scripts/setup.sh` ends by saying what to do with NOT AVAILABLE steps, not only FALSE and MANUAL ones.

#### The release from a tag push (R5)

- A pushed version tag now does the rest. A new Release workflow creates the GitHub release, with git-cliff's notes for that tag. The Publish workflow starts from the tag push too, instead of from the GitHub release. See [Release workflow](#release-workflow).
- `scripts/release.sh` no longer runs `gh release create`. It waits for the Release workflow, and shows the release.
- The publish no longer depends on who created the release. A release made with GitHub's own token never started the Publish workflow.

#### Import rules (R8)

- import-linter checks the imports between the package's modules, in pre-commit and CI. Every project starts with one rule: no import cycles. A bigger project can add layers. See [Import rules](#import-rules).

#### Git submodules (R9)

- `.github/dependabot.yml` has a `gitsubmodule` entry, commented out, and a pre-commit hook stops a commit that adds a `.gitmodules` file while the entry is still off. See [Git submodules](#git-submodules).

#### README sections (R10)

- A new project's README starts with a CI badge, a license badge, and the usual sections: Features, Install, Usage, Configuration, Contributing, Security, Changelog and License.
- Development is now called Contributing. It still links to `CONTRIBUTING.md`.
- Existing projects keep their README: template updates skip it. Copy the badges or sections you want from a new project.

#### Auto-merge (R11)

- Dependabot's pull requests and the template update merge by themselves once CI is green. See [Auto-merge](#auto-merge).
- CI has a last job, **CI passed**, that needs every other job. A ruleset in `.github/rulesets/` makes it required on the default branch. Admins bypass it.
- A new step in `SETUP.md`, "Auto-merge". `scripts/setup.sh` allows auto-merge and creates the ruleset. Rulesets on a private repo need a paid plan, so there it shows NOT AVAILABLE.
- Existing projects: `SETUP.md` is your own, so add this line yourself, then run `scripts/setup.sh`:
  `- [ ] **Auto-merge** (setup:auto-merge): Dependabot's and the template update's pull requests merge once "CI passed" is green.`

#### A release reaches every project right away (R3)

- initi8's Release workflow starts the Template update workflow in every project the GitHub App is installed on, right after it creates the GitHub Release. Before, projects found a release on Monday.
- The Template update workflow also starts on the event `initi8-release`.
- Needs the App's credentials in initi8 too. See [Releasing initi8](#releasing-initi8). Without them, nothing changes.

#### File sync (R4)

- A new File sync workflow copies files from other repos, every Monday. It opens a pull request when a copy changed. See [File sync](#file-sync).
- The list is `.github/sync-files.toml`, empty by default, so nothing happens until you add an entry.
- A private source needs the GitHub App installed on it. The workflow reads sources with a token that can only read.

Existing projects: the update changes `.pre-commit-config.yaml`, `scripts/setup.sh`, `scripts/release.sh` and the Publish workflow, and adds the Release workflow. The update also adds import-linter to the dev dependencies, and `[tool.importlinter]` to `pyproject.toml`. If the project has an import cycle, the check names the import to remove. PyPI's trusted publisher still matches: it checks the workflow's file name, not what starts it. It also adds the CI passed job to `ci.yml`, the Auto-merge workflow, and `.github/rulesets/`. `template-update.yml` gets the `initi8-release` event. The File sync workflow, its script and an empty `.github/sync-files.toml` are new.

### v0.36.0 — 2026-12-02

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [Unreleased](#unreleased)
  - **v0.36.0 — 2026-12-02**
  - [v0.35.1 — 2026-12-02](#v0351--2026-12-02)
  - [v0.35.0 — 2026-12-02](#v0350--2026-12-02)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

#### zizmor without the wait (R12)

- CI runs zizmor itself, and shows its findings as annotations on the run. A finding still fails the job. The job takes seconds instead of about three minutes, so `scripts/ship.sh` and `scripts/release.sh` are faster too. See [Workflow security](#workflow-security).
- A new Code scanning workflow sends the findings to the Security tab on public repos: after a push to main that changes a workflow, and every Monday.
- initi8's own CI runs zizmor the same way, without the Security tab.

#### Spelling in pre-commit and CI (R7)

- cspell now checks spelling in pre-commit and in a CI `spelling` job too, not only in VS Code. Same words list: `cspell.config.yaml`. See [Spell checking](#spell-checking).
- `.github/cspell-cli.yaml` adds the Swedish dictionary for the command line, in projects with `en,sv`.

#### CodeQL, and steps that cost money (R6)

- `SETUP.md` gets a step for CodeQL code scanning. `scripts/setup.sh` turns on GitHub's default setup where the plan allows it. See [Setup checklist](#setup-checklist).
- On a private repo, push protection and CodeQL show NOT AVAILABLE instead of FALSE: GitHub only offers them for free on public repos.

#### The GitHub App in a few clicks (R2)

- `scripts/github-app.sh` creates the GitHub App for template updates from a manifest: it opens GitHub's page with the name and permissions filled in, and you click Create. It stores the client ID and the key in the repo, and opens the page to install the App. See [Automatically, every week](#automatically-every-week).
- It keeps the App's key in `~/.config/initi8/github-app/`, readable only by you, so the next project reuses the same App. The key is never printed, and goes to `gh` through its input, never on the command line.

Existing projects: the update changes `ci.yml` and `.pre-commit-config.yaml`, and adds `code-scanning.yml` and `.github/cspell-cli.yaml`. Words your project uses but its `cspell.config.yaml` lacks now fail pre-commit and CI. `scripts/template-update.sh` stops at pre-commit and lists them. Add the real ones to `words:`, then run `scripts/template-update.sh --continue`. `SETUP.md` is the project's own, so a project that has one gets the CodeQL step only if you add this line under Security:
`- [ ] **CodeQL code scanning** (setup:codeql): GitHub analyzes the code for security bugs on every push and pull request. Free for public repos.`
Then run `scripts/github-app.sh` once per project, to replace the "template updates" step's issue with automatic pull requests.

### v0.35.1 — 2026-12-02

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [Unreleased](#unreleased)
  - [v0.36.0 — 2026-12-02](#v0360--2026-12-02)
  - **v0.35.1 — 2026-12-02**
  - [v0.35.0 — 2026-12-02](#v0350--2026-12-02)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

#### Documentation

- `ROADMAP.md` shows the priority and effort scales as numbered lists, instead of one long paragraph.

Existing projects: nothing to do.

### v0.35.0 — 2026-12-02

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [Unreleased](#unreleased)
  - [v0.36.0 — 2026-12-02](#v0360--2026-12-02)
  - [v0.35.1 — 2026-12-02](#v0351--2026-12-02)
  - **v0.35.0 — 2026-12-02**
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

#### Spelling

- The spell checker knows the template's own words: pypi, pycache, htmlcov, mypy, pydantic, sqlalchemy, conftest, deptry, zizmor and more. VS Code's Problems tab no longer fills up with them.
- It skips `.cruft.json`, where names with letters like ö are written as escape codes.
- The author's name and GitHub account come from your answers, instead of a fixed name.

#### Merge leftovers

- pre-commit now stops a commit with conflict markers left in it, or a TOML or YAML file that no longer parses, like a duplicate key in `pyproject.toml`. Both happened in sweidentipy after template updates. initi8 checks its own files the same way.
- Two more lessons learned in `ARCHITECTURE.md`, with what guards them now.

#### Roadmap IDs

- Every idea in `ROADMAP.md` has an ID, like R7, to refer to it in conversations, issues and commits. IDs never change or get reused. A test checks that they're unique, and that the table stays sorted.
- The meta branch for issues that follow the repo moved to the ice box, priority 5.

#### Setup checklist (R1)

- Every project gets `SETUP.md`: the one-time GitHub settings it needs, as a checklist built from your answers. Dependabot alerts and security updates, private vulnerability reporting, push protection, credentials for template updates, PyPI trusted publishing, Pages and integration test secrets. See [Setup checklist](#setup-checklist).
- `scripts/setup.sh` does the steps `gh` can do, checks the rest, prints TRUE, FALSE or MANUAL for each, and ticks the boxes that are done.
- A new Setup workflow opens an issue for each open step, and closes it when its box is ticked. Closing an issue as not planned skips the step.
- `scripts/new-project.sh` runs the setup before the first push.

Existing projects: the update changes `cspell.config.yaml` and `.pre-commit-config.yaml`. pre-commit installs the new hooks on the next commit. The update also adds `SETUP.md`, `scripts/setup.sh` and the Setup workflow. Run `scripts/setup.sh`, then add `"SETUP.md"` to `"skip"` in `.cruft.json`.

<!-- releases end -->

Every release has its own file in [docs/releases/](docs/releases/), and a page under GitHub's [Releases](https://github.com/niklasskoldmark/initi8/releases).
Changes from before the first release are in [before-v0.19.0.md](docs/releases/before-v0.19.0.md).
[CHANGELOG.md](CHANGELOG.md) lists every commit, sorted by release.

## TODO

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- **TODO**
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

The ideas for later, with an ID like R7, priority and effort, are in [ROADMAP.md](ROADMAP.md). So are the notes on the bigger ones: project sizes, a shared environment, deployment, other platforms and publishing targets.

## Maintaining this template

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- **Maintaining this template**
  - [Scripts for initi8](#scripts-for-initi8)
  - [Releasing initi8](#releasing-initi8)
  - [Checks for initi8 itself](#checks-for-initi8-itself)

</details>
<!-- TOC end -->


A new Python version: change `_python_newest` in `cookiecutter.json`. CI, the classifiers and the pre-generation check follow.

Never edit `{{cookiecutter.project_slug}}/.cruft.json`. It's only a placeholder. `cruft create` writes the real one.
If the template changes it, `cruft update` tries to patch every project's real `.cruft.json` and fails with a `.cruft.json.rej`. The update test in CI catches that.

Once, after cloning: run `uv sync`. It installs initi8's own dev tools, and pre-commit runs them on every commit.

initi8's own [ARCHITECTURE.md](ARCHITECTURE.md) has the diagrams of how a project fits together, initi8's own parts, its decisions and its lessons learned. [ROADMAP.md](ROADMAP.md) has the ideas for later.

When you change the template, `AGENTS.md` at the root has the checklist. Coding assistants read it by themselves. In short:

1. Push to a branch and open a pull request. CI generates test projects and runs their checks. See [Checks for initi8 itself](#checks-for-initi8-itself).
2. Update this README in the same change, not later:
   - A new tool: a row in [Stack](#stack), with links to its home page, docs, GitHub and Wikipedia. If Wikipedia has no article on the tool, link the concept.
   - A new tool, file or service: add it to the diagrams in [ARCHITECTURE.md](ARCHITECTURE.md), with the right shape.
   - A new option: a row in [Variables](#variables), and a section that explains the choices.
   - A new check: a row and a section in [Checks](#checks-in-a-generated-project).
3. Add notes to `docs/releases/unreleased.md`: what changed, why, and what a project has to do. They show up in [What's new](#whats-new), and become the release's notes. See [Releasing initi8](#releasing-initi8).
   Commit messages follow Conventional Commits here too. The commit-msg hook and CI check them.
4. Render the diagrams to check them, for example at [mermaid.live](https://mermaid.live).

### Scripts for initi8

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)
  - **Scripts for initi8**
  - [Releasing initi8](#releasing-initi8)
  - [Checks for initi8 itself](#checks-for-initi8-itself)

</details>
<!-- TOC end -->

The scripts in `scripts/` run the common jobs. Each one stops at the first step that fails, and lists the steps it didn't run, with `scripts/steps.sh`:

| Script | What it does |
|--------|--------------|
| `scripts/check.sh` | Every check on all files, like CI |
| `scripts/ship.sh` | Pushes main, and waits for CI on that commit |
| `scripts/release.sh [patch\|minor\|major]` | Releases initi8. See [Releasing initi8](#releasing-initi8) |
| `scripts/new-project.sh <project-slug> [--public]` | Run it in the folder where the project should go, like `~/local/repos`. Creates the project from the newest release with your `~/.cookiecutterrc` defaults, makes the first commit, and creates the GitHub repo. Private unless you add `--public` |

Generated projects get `check.sh`, `ship.sh`, their own `release.sh`, and `template-update.sh`. `steps.sh`, `ship.sh`, `check.sh` and `.github/scripts/wait_for_ci.sh` are the same in both. CI and pre-commit check that the copies match, and shellcheck checks every script.

### Releasing initi8

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)
  - [Scripts for initi8](#scripts-for-initi8)
  - **Releasing initi8**
  - [Checks for initi8 itself](#checks-for-initi8-itself)

</details>
<!-- TOC end -->

Projects only get released versions. A release is a tag, like `v0.22.0`.

**While you work,** write what each change means for a project in `docs/releases/unreleased.md`. One `##` heading per topic, with short bullets below it: what changed, why, and what an existing project has to do. The What's new section in this README shows it right away.

**To release,** run:

```bash
scripts/release.sh minor
```

Use `patch` for fixes, and `major` for changes a project has to act on. The script stops at the first step that fails, and lists the steps it didn't run:

1. checks that you're on main, with nothing uncommitted, and that `unreleased.md` has notes;
2. pushes, and waits for CI on that commit with `.github/scripts/wait_for_ci.sh`;
3. runs `bump-my-version`, pushes the tag, and waits for the Release workflow;
4. shows the new GitHub Release.

`bump-my-version` first checks that `unreleased.md` has notes. Without them it stops before changing anything: a release without notes tells a project nothing. Then it:

1. raises the version in initi8's `pyproject.toml`;
2. renames `unreleased.md` to `v0.22.0.md`, with the date, and starts a new `unreleased.md`;
3. updates What's new and the tables of contents in this README;
4. writes `CHANGELOG.md` with git-cliff;
5. commits everything as `chore(release): v0.22.0` and tags it.

The tag push starts the **Release** workflow. It creates the GitHub Release: the notes from `docs/releases/v0.22.0.md`, then every commit in the release, sorted by git-cliff.
Then it starts the Template update workflow in every project the GitHub App is installed on, so they get the release right away. Without the App, they find it the next Monday. Either way, the update links to the Release page.

**To push a release to every project,** initi8 needs the App's credentials too. Run this once, in your initi8 clone:

```bash
python3 "{{cookiecutter.project_slug}}/.github/scripts/github_app.py"
```

It reuses the App you made for your projects, and stores its variable and secret in initi8. It also opens the page to install the App. initi8 itself doesn't need it, so leave initi8 out. The Release workflow asks for a token with only Contents, enough to send each project a `repository_dispatch` event. A project that can't be reached gets a warning on the run, not a failure.

The notes live in the repo, because GitHub's Releases aren't part of git: a clone or a move to another host doesn't bring them. Tags and `docs/releases/` do. The GitHub Release is only a view of them.
To create or update the Release for an older tag, run the workflow by hand: `gh workflow run release.yml -f tag=v0.21.0`. Only the newest tag is marked Latest.

```mermaid
flowchart LR
  script("scripts/release.sh<br>waits for CI first"):::tool
  notes["docs/releases/unreleased.md"]:::file
  bump("bump-my-version"):::tool
  file["docs/releases/v0.22.0.md<br>README What's new<br>CHANGELOG.md"]:::file
  tag["tag v0.22.0"]:::file
  wf{{"Release workflow"}}:::service
  rel{{"GitHub Release"}}:::service
  upd{{"Template update workflow<br>in each project"}}:::service

  script -- "runs" --> bump
  notes --> bump
  bump -- "renames, updates" --> file
  bump -- "commits and tags" --> tag
  tag -- "push starts" --> wf
  file -- "notes" --> wf
  wf -- "creates" --> rel
  wf -- "starts it, with the App" --> upd
  tag -- "or next Monday" --> upd
  upd -- "links to" --> rel

  classDef tool fill:#dbeafe,stroke:#1e40af,color:#0b1220
  classDef file fill:#fef9c3,stroke:#a16207,color:#0b1220
  classDef service fill:#dcfce7,stroke:#15803d,color:#0b1220
```

Which number to raise, from a project's point of view:

| Bump | When | Example |
|------|------|---------|
| `major` | A project may need work by hand after the update | A variable renamed or removed, a file moved |
| `minor` | New options, checks or files. The update merges by itself | A new CI job, a new variable with a default |
| `patch` | Fixes | A wrong setting, a broken link |

Release when a set of changes is done and CI is green, not after every commit.

### Checks for initi8 itself

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Dev container](#dev-container)
- [Coding assistants](#coding-assistants)
- [Secrets](#secrets)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [File sync](#file-sync)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)
  - [Scripts for initi8](#scripts-for-initi8)
  - [Releasing initi8](#releasing-initi8)
  - **Checks for initi8 itself**

</details>
<!-- TOC end -->

initi8 uses the same tools it gives its projects.
They run in two places.

**On every commit**, through `.pre-commit-config.yaml` at the root:

- ruff and ty on the hooks, `.github/scripts/markdown_toc.py` and the tests.
- pytest on the tests in `tests/`. See below.
- zizmor on initi8's own workflows.
- What's new, from `docs/releases/`, and the tables of contents in this README.
- A check that the shared scripts are the same as their copies in the template: `markdown_toc.py`, `wait_for_ci.sh`, `steps.sh`, `ship.sh` and `check.sh`.
- shellcheck on every shell script, initi8's and the template's.
- gitleaks on the staged files.
- No macOS or Windows system files.

**On every push and pull request**, through `.github/workflows/ci.yml` at the root:

- The same lint, type, test and copy checks. They always run, since the tests check this README too.
- A `changes` job that sorts the changed files, like in a generated project. A documentation-only change skips the update and template jobs, and zizmor only runs when a workflow changed. A README edit then takes about half a minute, not three.
- The diagrams job. It renders every Mermaid diagram in this README with mermaid-cli. A diagram GitHub can't draw fails here.
- gitleaks on all of git history.
- zizmor, with its findings as annotations on the run. No upload to the Security tab, which made every run wait about three minutes.
- The update job. It creates a project from the previous commit with `cruft create`, updates it to this commit with `cruft update`, and runs its checks. It runs twice: with the defaults, and with every option on. Any `.rej` file fails the job. So a change that existing projects can't take fails here, not in their Monday pull requests.
- The template job. It generates five projects with different options, and runs each project's own checks in it:
  - nothing left unrendered, like a stray `cookiecutter.` variable;
  - ruff, ty, pytest with the coverage floor, and pip-audit;
  - zizmor on the generated workflows;
  - the package check: build, twine, `py.typed` in the wheel, import the wheel alone;
  - CI's Python versions and the classifiers start at `python_requires`;
  - the tables of contents;
  - `mkdocs build --strict` when `use_mkdocs` is on.

| Test project | Python | Options |
|--------------|--------|---------|
| defaults | 3.11 | the defaults in `cookiecutter.json` |
| everything on | 3.15 | Apache-2.0, mkdocs, integration tests, Swedish, no Copilot instructions, table of contents, dev container. The dev container is built and started with the devcontainer CLI, and the tests run inside it |
| internal | 3.12 | Proprietary, integration tests, Swedish |
| copyleft and docs | 3.13 | GPL-3.0-or-later, mkdocs |
| EUPL, hyphenated name | 3.14 | `project_slug=my-generated`, so `package_name` is `my_generated`. EUPL-1.2, no Copilot instructions, `python_requires=>=3.13` |

A new option gets a value in at least one row, both on and off. Add it to the matrix in `.github/workflows/ci.yml`.
Each row also uses a different Python version, so all supported versions get a test project.
A `commits` job checks initi8's own commit messages, the same way as in a generated project.

The tests in `tests/` check the parts with logic of their own:

- `test_hooks.py` generates projects with cookiecutter, and checks what the hooks did:
  - bad answers stop before any file is written, like a hyphen in `package_name`, `json` as a name, or `python_requires=>=3.10`;
  - `project_slug`, `package_name` and `class_name` fit together, also with hyphens and dots;
  - each option keeps or removes the right files, and changes the VS Code settings it should;
  - each of the seven licenses gives the right `LICENSE` file and metadata;
  - the Python versions in CI and the classifiers follow `python_requires`;
  - the scripts are there and executable;
  - ruff stops an `import requests`, with the httpx message.
- `test_readme.py` checks this README: the tables of contents and What's new are up to date, every link to a heading has a heading, and every link to a file has a file. The same for the links in `docs/releases/`.
- `test_release_notes.py` tests the release notes script: the rename at a release, the What's new block, and the notes for the GitHub Release.
- `test_markdown_toc.py` tests the table of contents script: anchors, code blocks, the boxes, `--restore`, `--check` and `--if-github`. Its doctests run too.

Coverage must stay at 90% or more. It only measures `markdown_toc.py`. The hooks run inside cookiecutter, where coverage can't follow them, so the generated files are what the tests check.

The template's own workflows aren't checked in initi8 directly. They have Jinja in them until a project is generated, so zizmor checks them in the test projects instead.

Dependabot keeps three things up to date: initi8's own actions, its dev tools in `uv.lock`, and the actions pinned in the template's workflows. Every generated project inherits those pins. If Dependabot can't read the template folder because of the braces in its name, remove that entry in `.github/dependabot.yml`.

```mermaid
flowchart LR
  push{{"push or pull request<br>to initi8"}}:::service
  ci{{"initi8 CI"}}:::service
  own["hook and scripts<br>initi8's workflows"]:::file
  cc("cookiecutter"):::tool
  gen["five test projects<br>different options"]:::file
  checks("ruff, ty, pytest, pip-audit,<br>zizmor, markdown_toc, mkdocs"):::tool
  gl("gitleaks"):::tool
  cr("cruft create<br>at the previous commit"):::tool
  up("cruft update<br>to this commit"):::tool
  old["two updated projects<br>defaults, everything on"]:::file

  push --> ci
  ci --> cr
  cr -- "generates" --> old
  up -- "updates, no .rej allowed" --> old
  ci -- "ruff, ty, pytest, zizmor" --> own
  ci -- "all of git history" --> gl
  ci --> cc
  cc -- "generates" --> gen
  checks -- "run inside each" --> gen

  classDef tool fill:#dbeafe,stroke:#1e40af,color:#0b1220
  classDef file fill:#fef9c3,stroke:#a16207,color:#0b1220
  classDef service fill:#dcfce7,stroke:#15803d,color:#0b1220
```
