# initi8

Cookiecutter template for Python packages — Niklas Sköldmark's canonical stack.

## Contents

<!-- TOC start: generated from [TOC]. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
  - [The layers](#the-layers)
  - [Which file configures which tool](#which-file-configures-which-tool)
  - [A project's lifetime](#a-projects-lifetime)
  - [What happens on a commit and a push](#what-happens-on-a-commit-and-a-push)
  - [How template updates reach a project](#how-template-updates-reach-a-project)
- [Usage](#usage)
  - [Create a new project](#create-a-new-project)
  - [Variables](#variables)
  - [First-time setup after generation](#first-time-setup-after-generation)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
  - [PyPI trusted publishing setup](#pypi-trusted-publishing-setup)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
  - [Automatically, every week](#automatically-every-week)
  - [By hand](#by-hand)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
  - [Notes on the bigger ideas](#notes-on-the-bigger-ideas)
- [Maintaining this template](#maintaining-this-template)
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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
|  | **EditorConfig** | Tells any editor the basic file rules: 2-space indent, UTF-8, a newline at the end. VS Code reads it with the EditorConfig extension. JetBrains and many others read it by themselves. | [Home](https://editorconfig.org) · [GitHub](https://github.com/editorconfig/editorconfig) · [Wikipedia](https://en.wikipedia.org/wiki/EditorConfig) |
|  | **cSpell** | Spell checks code and comments in VS Code. English, or English and Swedish. | [Home](https://cspell.org) · [GitHub](https://github.com/streetsidesoftware/cspell) |
|  | **GitHub Copilot** (optional) | Writes a commit message from your staged changes when you click the sparkle button in Source Control. With `copilot_commit_messages=true` it follows Conventional Commits. See [Commit messages](#commit-messages). | [Docs](https://docs.github.com/copilot) · [Wikipedia](https://en.wikipedia.org/wiki/GitHub_Copilot) |
| Test | **pytest** | Runs the tests in `tests/` and the examples in docstrings (doctests). | [Home](https://pytest.org) · [Docs](https://docs.pytest.org) · [GitHub](https://github.com/pytest-dev/pytest) · [Wikipedia](https://en.wikipedia.org/wiki/Pytest) |
|  | **pytest-cov** | Measures how much of the code the tests run (coverage). Fails under 80%. | [Docs](https://pytest-cov.readthedocs.io) · [GitHub](https://github.com/pytest-dev/pytest-cov) · [Wikipedia: code coverage](https://en.wikipedia.org/wiki/Code_coverage) |
| Security | **pip-audit** | Checks the installed packages against a list of known vulnerabilities. | [GitHub](https://github.com/pypa/pip-audit) |
|  | **deptry** | Checks that every package `src/` imports is declared in `pyproject.toml`, and that every declared package is used. See [Dependency check](#dependency-check). | [Docs](https://deptry.com) · [GitHub](https://github.com/fpgmaas/deptry) · [Wikipedia: dependency hell](https://en.wikipedia.org/wiki/Dependency_hell) |
|  | **gitleaks** | Finds tokens, keys and passwords before they are committed, and in all of git history. | [Home](https://gitleaks.io) · [GitHub](https://github.com/gitleaks/gitleaks) |
|  | **zizmor** | Finds unsafe patterns in the GitHub Actions workflows. In CI through the official zizmor-action, which shows findings in the Security tab. | [Docs](https://docs.zizmor.sh) · [GitHub](https://github.com/zizmorcore/zizmor) · [Action](https://github.com/zizmorcore/zizmor-action) |
| Automation | **pre-commit** | Runs the checks on your machine every time you commit. Stops the commit if one fails. Also checks the commit message. | [Home](https://pre-commit.com) · [GitHub](https://github.com/pre-commit/pre-commit) |
|  | **conventional-pre-commit** | Checks that a commit message follows Conventional Commits, like `feat: add a parser`. git-cliff needs that format. Runs as a pre-commit hook after you write the message, and in CI. See [Commit message check](#commit-message-check). | [GitHub](https://github.com/compilerla/conventional-pre-commit) · [Conventional Commits](https://www.conventionalcommits.org) |
|  | **GitHub Actions** | Runs the workflows in `.github/workflows/` on GitHub: CI, security, template updates, publishing and optional integration tests. | [Docs](https://docs.github.com/actions) · [Wikipedia](https://en.wikipedia.org/wiki/GitHub#GitHub_Actions) |
|  | **GitHub App** (optional) | Your own small App that lets the Template update workflow push template changes and open pull requests. Each run gets a token that lasts one hour. See [Automatically, every week](#automatically-every-week). | [Docs](https://docs.github.com/apps) · [Action](https://github.com/actions/create-github-app-token) |
|  | **Dependabot** | Opens a pull request every week when a package or a GitHub Action is outdated. | [Docs](https://docs.github.com/code-security/dependabot) · [GitHub](https://github.com/dependabot/dependabot-core) · [Wikipedia: software bot](https://en.wikipedia.org/wiki/Software_bot) |
|  | **Markdown TOC** (optional) | Turns `[TOC]` or `[[_TOC_]]` in a Markdown file into a table of contents, on GitHub only, with a small Contents box under every heading. A pre-commit hook and a workflow keep it up to date. With `markdown_toc=true`. See [Table of contents](#table-of-contents). | [Wikipedia: table of contents](https://en.wikipedia.org/wiki/Table_of_contents) |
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
  - [The layers](#the-layers)
  - [Which file configures which tool](#which-file-configures-which-tool)
  - [A project's lifetime](#a-projects-lifetime)
  - [What happens on a commit and a push](#what-happens-on-a-commit-and-a-push)
  - [How template updates reach a project](#how-template-updates-reach-a-project)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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

New to this kind of setup? Start here. The diagrams go from the big picture to the details.

The diagrams use three kinds of boxes:

- **Blue, rounded:** a program you run, like ruff or uv.
- **Yellow, square:** a file or folder in the project.
- **Green, six-sided:** a service that runs on GitHub or PyPI.

### The layers

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
  - **The layers**
  - [Which file configures which tool](#which-file-configures-which-tool)
  - [A project's lifetime](#a-projects-lifetime)
  - [What happens on a commit and a push](#what-happens-on-a-commit-and-a-push)
  - [How template updates reach a project](#how-template-updates-reach-a-project)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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

A generated project involves four places.
The **template** is where it comes from.
The **project** is your code and its configuration files.
**Your machine** runs the programs while you work.
**GitHub** runs the same checks again, keeps things up to date and publishes releases.

```mermaid
flowchart TB
  subgraph legend["Legend"]
    direction LR
    lt("program you run"):::tool
    lf["file or folder"]:::file
    ls{{"service on GitHub or PyPI"}}:::service
  end

  subgraph tpl["Template"]
    initi8{{"initi8<br>this repo"}}:::service
  end

  subgraph proj["Your project: files"]
    direction LR
    code["src/ and tests/"]:::file
    priv["private/"]:::file
    pyp["pyproject.toml"]:::file
    cj[".cruft.json"]:::file
    wf[".github/"]:::file
  end

  subgraph mach["Your machine: programs"]
    direction LR
    cruft("cruft"):::tool
    uv("uv"):::tool
    vscode("VS Code"):::tool
    pc("pre-commit"):::tool
    ruff("ruff"):::tool
    ty("ty"):::tool
    pytest("pytest"):::tool
    gitleaks("gitleaks"):::tool
    zizmor("zizmor"):::tool
  end

  subgraph gh["GitHub: services"]
    direction LR
    ci{{"CI workflow"}}:::service
    tu{{"Template update<br>workflow"}}:::service
    dep{{"Dependabot"}}:::service
    pub{{"Publish workflow"}}:::service
    toc{{"Markdown TOC<br>workflow"}}:::service
  end

  pypi{{"PyPI"}}:::service

  tpl -- "cruft create<br>cruft update" --> proj
  mach -- "reads the config, checks the code" --> proj
  proj -- "git push" --> gh
  dep -- "pull request" --> proj
  tu -- "pull request" --> proj
  pub -- "on a GitHub release" --> pypi

  classDef tool fill:#dbeafe,stroke:#1e40af,color:#0b1220
  classDef file fill:#fef9c3,stroke:#a16207,color:#0b1220
  classDef service fill:#dcfce7,stroke:#15803d,color:#0b1220
  classDef step fill:#ffffff,stroke:#475569,color:#0b1220
```

Read it from the top:

- cruft copies the template into a new project. Later it brings template updates into the project.
- The programs on your machine read the configuration files and check the code.
- `git push` sends the code to GitHub. The workflows there run on every push.
- Dependabot and the Template update workflow send changes back as pull requests.
- The Publish workflow uploads a release to PyPI.

### Which file configures which tool

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
  - [The layers](#the-layers)
  - **Which file configures which tool**
  - [A project's lifetime](#a-projects-lifetime)
  - [What happens on a commit and a push](#what-happens-on-a-commit-and-a-push)
  - [How template updates reach a project](#how-template-updates-reach-a-project)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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

Most tools read their settings from `pyproject.toml`.
To change how a tool behaves, look there first.
The rest have their own small files.

```mermaid
flowchart LR
  pyp["pyproject.toml"]:::file
  pyp --> uv("uv"):::tool
  pyp --> hatch("hatchling"):::tool
  lic["LICENSE"]:::file --> hatch
  pyp --> ruff("ruff"):::tool
  pyp --> ty("ty"):::tool
  pyp --> pytest("pytest and coverage"):::tool
  pyp --> bump("bump-my-version"):::tool
  pyp --> cliff("git-cliff"):::tool
  pyp --> deptry("deptry"):::tool

  csp["cspell.config.yaml"]:::file --> cspell("cSpell"):::tool
  pcc[".pre-commit-config.yaml"]:::file --> pc("pre-commit"):::tool
  vsc[".vscode/"]:::file --> vscode("VS Code"):::tool
  ec[".editorconfig"]:::file --> vscode
  pcc --> cpc("conventional-pre-commit"):::tool
  cj[".cruft.json"]:::file --> cruft("cruft"):::tool
  wfs[".github/workflows/"]:::file --> actions{{"GitHub Actions"}}:::service
  dpb[".github/dependabot.yml"]:::file --> dep{{"Dependabot"}}:::service

  classDef tool fill:#dbeafe,stroke:#1e40af,color:#0b1220
  classDef file fill:#fef9c3,stroke:#a16207,color:#0b1220
  classDef service fill:#dcfce7,stroke:#15803d,color:#0b1220
  classDef step fill:#ffffff,stroke:#475569,color:#0b1220
```

### A project's lifetime

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
  - [The layers](#the-layers)
  - [Which file configures which tool](#which-file-configures-which-tool)
  - **A project's lifetime**
  - [What happens on a commit and a push](#what-happens-on-a-commit-and-a-push)
  - [How template updates reach a project](#how-template-updates-reach-a-project)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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

This is the loop you go through while working on a project.
The dotted arrows are changes that come to you as pull requests.

```mermaid
flowchart TB
  create["1. Create<br>uvx cruft create"]:::step
  setup["2. Set up<br>uv sync, pre-commit install"]:::step
  write["3. Write code<br>VS Code shows problems as you type"]:::step
  commit["4. Commit<br>pre-commit runs the checks"]:::step
  push["5. Push<br>the CI workflow runs the checks again"]:::step
  release["6. Release<br>bump-my-version, git-cliff, gh release create"]:::step
  pypi{{"PyPI"}}:::service

  create --> setup --> write --> commit --> push
  commit -- "a check fails: fix it" --> write
  push -- "more work" --> write
  push -- "ready to ship" --> release --> pypi

  dep{{"Dependabot<br>every week"}}:::service
  tu{{"Template update workflow<br>every week"}}:::service
  dep -. "pull request" .-> push
  tu -. "pull request" .-> push

  classDef tool fill:#dbeafe,stroke:#1e40af,color:#0b1220
  classDef file fill:#fef9c3,stroke:#a16207,color:#0b1220
  classDef service fill:#dcfce7,stroke:#15803d,color:#0b1220
  classDef step fill:#ffffff,stroke:#475569,color:#0b1220
```

- Steps 1 and 2 happen once per project. Step 2 also happens once per new machine.
- Steps 3 to 5 are the daily loop. Most problems are caught in step 3 or 4, before they reach GitHub.
- Step 6 happens when you want to publish a new version.

### What happens on a commit and a push

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
  - [The layers](#the-layers)
  - [Which file configures which tool](#which-file-configures-which-tool)
  - [A project's lifetime](#a-projects-lifetime)
  - **What happens on a commit and a push**
  - [How template updates reach a project](#how-template-updates-reach-a-project)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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

The same checks run twice: on your machine before a commit, and on GitHub after a push.
The local run catches problems early. The GitHub run makes sure nothing slips past, even with `git commit --no-verify`.

```mermaid
sequenceDiagram
  actor You
  participant PC as pre-commit
  participant GH as GitHub CI workflow
  participant PyPI

  You->>PC: git commit
  PC->>PC: ruff check and ruff format
  PC->>PC: ty
  PC->>PC: zizmor, if a workflow changed
  PC->>PC: pytest, with doctests and coverage
  PC->>PC: gitleaks on the staged files
  PC->>PC: deptry, and no macOS or Windows system files
  PC->>PC: table of contents in .md files, on GitHub
  You->>PC: write the commit message
  PC->>PC: conventional-pre-commit on the message
  alt a check fails
    PC-->>You: commit stopped, read the message
  else all pass
    PC-->>You: commit done
  end

  You->>GH: git push
  par test job, once per Python version, 3.11 to 3.15
    GH->>GH: ruff, ty, pytest, pip-audit
  and package job
    GH->>GH: build, twine check, import the wheel alone
  and commits job
    GH->>GH: every new commit message and the PR title
  and security job
    GH->>GH: gitleaks on all history
  and zizmor job
    GH->>GH: zizmor-action, findings to the Security tab
  end
  GH-->>You: green or red mark on the commit

  You->>GH: gh release create
  GH->>PyPI: Publish workflow uploads the new version
```

### How template updates reach a project

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
  - [The layers](#the-layers)
  - [Which file configures which tool](#which-file-configures-which-tool)
  - [A project's lifetime](#a-projects-lifetime)
  - [What happens on a commit and a push](#what-happens-on-a-commit-and-a-push)
  - **How template updates reach a project**
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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

```mermaid
sequenceDiagram
  participant T as initi8 (template)
  participant W as Template update workflow
  participant C as cruft
  participant P as Your project
  actor You

  Note over W: every Monday, or Run workflow in the Actions tab
  W->>T: newest release tag, like v0.19.0
  W->>C: cruft check --checkout the release
  C->>P: read .cruft.json: template URL and commit
  C->>T: is the project on that release?
  alt up to date
    C-->>W: nothing to do
    W->>P: close an open update issue, if there is one
  else a GitHub App or a token is set up
    W->>C: cruft update --checkout the release
    C->>T: render the old and the new template version
    C->>P: apply the difference on the branch template-update
    W->>P: commit, push, open a pull request. CI starts by itself
    P-->>You: pull request, listing any file that didn't merge
    You->>P: review, fix those files, merge
  else no credentials
    W->>P: open an issue with the commands for the release
    You->>P: run the update by hand, push, merge
  end
```

The section [Staying in sync with the template](#staying-in-sync-with-the-template) explains the commands, and how to set up the App or the token.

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
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
uvx cruft create --skip CHANGELOG.md https://github.com/niklasskoldmark/initi8

# with cookiecutter
uvx cookiecutter https://github.com/niklasskoldmark/initi8
```

`--skip CHANGELOG.md` tells cruft that the changelog belongs to the project. A later template update never touches it.
The template only ships an empty starting changelog, and git-cliff writes the rest.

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
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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

For a public repo, turn on private vulnerability reporting, so the link in `SECURITY.md` works: Settings → Advanced Security → **Private vulnerability reporting**. See [Security policy](#security-policy).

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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
├── README.md
├── LICENSE
├── SECURITY.md             how to report a vulnerability privately
├── CHANGELOG.md            written by git-cliff
├── src/
│   └── mypackage/          package_name: my-package becomes my_package here
│       ├── __init__.py     the public API and __version__
│       ├── core.py         the main code
│       ├── helpers.py      scratch space while the structure takes shape
│       └── py.typed
├── tests/
│   ├── test_core.py        one test file per module
│   ├── test_init.py
│   └── integration/        optional
├── docs/                   optional, with mkdocs
├── private/                your own files, kept out of git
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
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
| Commit messages  | conventional-pre-commit                 | A commit message or PR title isn't a Conventional Commit          |
| Package          | `uv build`, then `uvx twine check --strict dist/*` | The built package is broken, or misses `py.typed`. CI only |

Run all of them by hand with `uv run pre-commit run --all-files`.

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
  - **Docstrings**
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
  - [Docstrings](#docstrings)
  - **Doctests**
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - **Coverage floor**
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - **Secret scanning**
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - **Workflow security**
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
Locally the pre-commit hook runs it. In CI the official [zizmor-action](https://github.com/zizmorcore/zizmor-action) runs it in a job of its own.
On public repos its findings show up in the Security tab, under Code scanning, where you can review and dismiss them.
On private repos without GitHub Advanced Security they show up in the job's log, and fail the job.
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
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - **Dependabot**
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - **Dependency check**
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - **macOS and Windows files**
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - **Security policy**
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - **Commit message check**
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - **Package check**
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - **Python versions**
  - [Typed package](#typed-package)
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - **Typed package**
  - [Editor settings](#editor-settings)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
  - [Docstrings](#docstrings)
  - [Doctests](#doctests)
  - [Coverage floor](#coverage-floor)
  - [Secret scanning](#secret-scanning)
  - [Workflow security](#workflow-security)
  - [Dependabot](#dependabot)
  - [Dependency check](#dependency-check)
  - [macOS and Windows files](#macos-and-windows-files)
  - [Security policy](#security-policy)
  - [Commit message check](#commit-message-check)
  - [Package check](#package-check)
  - [Python versions](#python-versions)
  - [Typed package](#typed-package)
  - **Editor settings**
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
- **Private folder**
- [Integration tests](#integration-tests)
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
- [Private folder](#private-folder)
- **Integration tests**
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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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

`cspell.config.yaml` holds the languages and the project's own words.
VS Code underlines unknown words when the Code Spell Checker extension is installed.

With `spell_languages=en,sv`, the project also gets:

- The Swedish dictionary in `cspell.config.yaml`. It needs the "Swedish - Code Spell Checker" extension, which VS Code recommends.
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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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

From most to least permissive:

| License | In short | Good for | Watch out for |
|---------|----------|----------|---------------|
| **MIT** | Do anything, keep the notice | Small libraries you want widely used | No explicit patent grant |
| **Apache-2.0** | Like MIT, plus an explicit patent grant | Libraries companies will adopt | Longer. Changed files must be marked. Can't be combined with GPLv2-only code |
| **BSD-3-Clause** | Like MIT, plus "don't use my name to promote yours" | Same as MIT | Little practical difference from MIT |
| **MPL-2.0** | Changes to your files must stay open. Can be combined with closed code | Keeping your own code open without forcing it on users | Copyleft applies file by file |
| **GPL-3.0-or-later** | Anything built on it and distributed must also be GPL | Making sure all derived work stays open | Many companies avoid GPL dependencies |
| **EUPL-1.2** | The EU's copyleft license, legally valid in all EU languages | Public sector code in Sweden and the EU | Less known outside Europe |
| **Proprietary** | All rights reserved | Internal tools that are not to be shared | A public repo is still readable, but can't be legally reused |

Permissive licenses (MIT, Apache, BSD) let others close their changes.
Copyleft licenses (MPL, GPL, EUPL) make others share their changes on the same terms.
Not sure? [choosealicense.com](https://choosealicense.com) walks you through it.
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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
uv run bump-my-version bump patch
git push --follow-tags
gh release create v0.1.1 --generate-notes
```

1. `bump-my-version bump` raises the version: `patch` for 0.1.0 → 0.1.1, `minor` for 0.2.0, `major` for 1.0.0. Before it commits, it runs its `pre_commit_hooks` from `pyproject.toml`:
   - `uv lock`, so `uv.lock` has the new version;
   - `git-cliff --tag v<new version>`, so `CHANGELOG.md` gets a section for this release;
   - `git add` for both files.
   Then it commits everything as `chore(release): v<new version>`, and tags the commit.
2. `git push --follow-tags` pushes the commit and the tag.
3. `gh release create` makes a GitHub release from the tag. That starts the Publish workflow, which uploads to PyPI.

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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- **Staying in sync with the template**
  - [Automatically, every week](#automatically-every-week)
  - [By hand](#by-hand)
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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
  - **Automatically, every week**
  - [By hand](#by-hand)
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
| A token: the secret `TEMPLATE_UPDATE_TOKEN` | Runs `cruft update` on the branch `template-update`, pushes it and opens a pull request. CI starts by itself |
| A GitHub App: the variable `TEMPLATE_UPDATE_APP_CLIENT_ID` and the secret `TEMPLATE_UPDATE_APP_KEY` | The same as with a token, as the App. Each run gets a token that lasts one hour |

Why not the workflow's own token? GitHub's built-in token may never change files in `.github/workflows/`. No setting changes that: it stops a workflow from rewriting workflows, itself included. Most template releases touch a workflow, so an update pushed with it would be refused.

**The GitHub App** is the better choice. Nothing expires, and nothing is tied to your personal account. Create it once, and install it on every project:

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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
  - [Automatically, every week](#automatically-every-week)
  - **By hand**
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

```bash
git switch -c template-update
uvx cruft check --checkout v0.19.0
GIT_PAGER=cat uvx cruft update --checkout v0.19.0
```

Use the newest release, from initi8's [tags](https://github.com/niklasskoldmark/initi8/tags) or [CHANGELOG.md](CHANGELOG.md).
Without `--checkout`, cruft uses the version it used last time, or initi8's newest commit if it never had one.

At the prompt, `v` shows the changes, `y` applies them, `s` skips them but marks the project as up to date, and `n` cancels.

To give a variable a value other than its default, for example one that is new in the template:

```bash
uvx cruft update --variables-to-update '{"spell_languages": "en,sv"}'
```

Then look for `.rej` files, run the checks and commit:

```bash
find . -name "*.rej" -not -path "./.venv/*"
uv run pre-commit run --all-files
```

Good to know:

- cruft needs the full URL. It does not expand `gh:` shortcuts.
- `uvx cruft diff` doesn't preview an update. It shows how your project differs from the template version it is on now.
- See [What's new](#whats-new) for what an update brings, and why.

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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- **What's new**
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Newest first.
A generated project gets these changes with the Template update workflow, when they are part of a release, or by hand with `uvx cruft update`.

This section explains what a change means for your project, and what to do about it.
[CHANGELOG.md](CHANGELOG.md) lists every change, sorted by release. git-cliff writes it from the commit messages.

### 2026-12-02 — TODO: boundaries for coding agents

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - **2026-12-02 — TODO: boundaries for coding agents**
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- The optional dev container moves up to priority 2. Inside it, an agent only sees the project.
- New TODO row: a guide and a macOS script for a separate agent user, with shared and private folders like between people who share a computer.

### 2026-12-02 — TODO: `.aiignore` and secrets outside the project

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - **2026-12-02 — TODO: .aiignore and secrets outside the project**
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- The TODO row for assistant ignore files now has a design: `.aiignore` as the source, each tool's file generated from it with a section of its own that's kept, and Claude Code's deny rules merged into its settings.
- New TODO row: secrets outside the project folder. Ignore files and instructions don't stop an assistant that runs commands. Out of the folder is the only reliable place.

### 2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - **2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5**
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- Effort uses 1 to 5, like priority. 1 is about an hour, 5 a month or more.
- New TODO rows: `gh` commands for releases and pull requests, a project description for people and coding assistants, ignore rules and an agent workflow for the assistants, and mirroring of external documents.

### 2026-12-02 — template updates that can push

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - **2026-12-02 — template updates that can push**
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- The Template update workflow failed on its first real run. GitHub's built-in token may never change workflow files, and the update changed `ci.yml`. No setting fixes that.
- It now works at three levels. With nothing set up, it opens an issue with the commands to run the update by hand. With a token or a GitHub App, it opens the pull request itself, and CI starts by itself. See [Automatically, every week](#automatically-every-week).
- The pull request lists files with conflict markers too, not only `.rej` files.
- The repo setting "Allow GitHub Actions to create and approve pull requests" isn't needed any more.
- The TODO list has an Effort column, and new rows: the setup checklist, an App created from a manifest, releases pushed to every project at once, and file sync from other repos.

Existing projects: nothing to do for the issue level. For pull requests, set up the App or the token.

### 2026-12-02 — fixes for the optional TOC

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - **2026-12-02 — fixes for the optional TOC**
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- initi8's own Markdown TOC workflow expanded the `[TOC]` in the template's README. Every new project with `markdown_toc=true` would have started with a frozen list. The workflow now skips the template folder, like the pre-commit hook already did, and a test checks that the tag stays.
- The tests ignore `~/.cookiecutterrc`. Personal defaults, like `markdown_toc: "true"`, made the default test project look different on your machine than in CI.

### 2026-12-02 — dependency check, system files, security policy, optional TOC

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - **2026-12-02 — dependency check, system files, security policy, optional TOC**
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- **deptry** checks that `src/` imports only declared packages, and that every declared package is used. In pre-commit and CI. See [Dependency check](#dependency-check).
- **macOS and Windows files** like `.DS_Store` are in `.gitignore`, and a pre-commit hook stops them even if they get past it. See [macOS and Windows files](#macos-and-windows-files).
- **`SECURITY.md`** tells people how to report a vulnerability privately. In a public repo, turn on private vulnerability reporting once. See [Security policy](#security-policy).
- **Dependabot updates pre-commit hooks** too. For gitleaks, a CI step says when the pinned binary needs the same version. See [Dependabot](#dependabot).
- **`markdown_toc` is an option now**, `false` by default. Set it in `~/.cookiecutterrc` to get it in all your projects. See [Variables](#variables).
- initi8's CI checks its own README: tables of contents, links, and every Mermaid diagram renders.
- TODO: the dev container is split in two. A small optional dev container first, the shared CI and deployment environment after it.

Existing projects:

- **To keep the tables of contents**, add `"markdown_toc": "true"` to the `context` in `.cruft.json` before you update. Otherwise the update removes the script, the hook and the workflow.
- **deptry may find real problems** on the first run. Fix them in the same pull request. For example, a package `src/` imports directly, but only gets through another one.

### 2026-12-02 — releases

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - **2026-12-02 — releases**
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- initi8 has versions now. A release is a tag like `v0.19.0`, with `CHANGELOG.md` written by git-cliff. See [Releasing initi8](#releasing-initi8).
- The Template update workflow follows releases: it updates a project to the newest tag, not the newest commit. Its pull request names the release. See [Automatically, every week](#automatically-every-week).
- Updating by hand: add `--checkout` with the release, like `uvx cruft update --checkout v0.19.0`. See [By hand](#by-hand).

### 2026-12-02 — tests for initi8 itself

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - **2026-12-02 — tests for initi8 itself**
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- `tests/` in initi8: the hooks, through cookiecutter, and `markdown_toc.py`. 66 tests, run by pre-commit and CI. See [Checks for initi8 itself](#checks-for-initi8-itself).
- A note in [Maintaining this template](#maintaining-this-template): never edit the placeholder `.cruft.json` in the template folder.

### 2026-12-02 — changelog sections, TOC workflow race

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - **2026-12-02 — changelog sections, TOC workflow race**
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- A breaking change is always in the changelog, under Breaking changes, first. Before, `chore!: drop Python 3.11` was skipped like any chore. See [Commit message check](#commit-message-check).
- `revert` and `build` get their own sections. `test` and `style` are left out, like `chore` and `ci`.
- The Markdown TOC workflow: two pushes close together no longer race. The second run waits, and pulls the first one's commit before it pushes.
- `package_name` can't be `test` or `tests`.

### 2026-12-02 — class name from the import name

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - **2026-12-02 — class name from the import name**
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- `class_name` now comes from `package_name`. `my.pkg` gave the class name `My.pkg` before, which isn't valid Python. Now it gives `MyPkg`.
- The pre-generation hook checks `class_name` too.
- `.ruff.toml` in the template folder stays. Without it, ruff in initi8 reads the template's `pyproject.toml`, which has Jinja in it, and stops with a parse error. The post-generation hook deletes it, so it never reaches a project.

### 2026-12-02 — package names, Python versions, update test

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - **2026-12-02 — package names, Python versions, update test**
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- New variable `package_name`, the import name. It comes from `project_slug`: `my-package` becomes `my_package`. Before, a hyphen in `project_slug` gave a package nobody could import. See [Variables](#variables).
- A pre-generation hook checks `project_slug`, `package_name` and `python_requires` before any file is written.
- CI and the classifiers follow `python_requires`. A project with `>=3.13` no longer tests 3.11 and 3.12. See [Python versions](#python-versions).
- initi8's CI tests `cruft update` from the previous commit, with the defaults and with every option on. See [Checks for initi8 itself](#checks-for-initi8-itself).
- The Template update workflow can't run twice at the same time.
- `cruft create --skip CHANGELOG.md` keeps template updates away from the changelog. For an existing project, see [Automatically, every week](#automatically-every-week).
- initi8 itself has an MIT LICENSE now.
- Existing projects: nothing to do. With an existing `project_slug`, `package_name` gets the same name, so no folder moves.

### 2026-12-02 — package check and release order

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - **2026-12-02 — package check and release order**
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- CI builds the package on every push, checks it with twine, checks that `py.typed` is in the wheel, and imports the wheel in a clean environment. See [Package check](#package-check).
- One failing Python version no longer cancels the others in the test matrix.
- `bump-my-version` now writes the changelog and updates `uv.lock` before it commits and tags. The tagged commit has its own changelog entry. `git-cliff` is no longer a separate step. See [Release workflow](#release-workflow).
- The release commit is `chore(release): v<version>`. The old default, "Bump version: …", would have failed the commit message check.
- The generated README's License section shows the license you picked. It said MIT for every license.

### 2026-12-02 — project layout

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - **2026-12-02 — project layout**
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- New section [Project layout](#project-layout): the file tree, and how it follows Real Python's recommendations.
- Tests mirror the package: `tests/test_core.py` for `core.py`, and `tests/test_init.py` for what `__init__.py` exposes. They replace `tests/test_<project>.py`.
- `helpers.py` stays, as scratch space for the start of a project. Its docstring now says to move helpers out as the structure grows, and to keep it empty in a published version.
- TODO: deptry for dependency checks, import-linter against circular imports.
- In an existing project, `cruft update` deletes `tests/test_<project>.py` if you haven't changed it. If you have, move your tests to `test_core.py` and `test_init.py` by hand.

### 2026-12-02 — commit message check, Python 3.14 and 3.15

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - **2026-12-02 — commit message check, Python 3.14 and 3.15**
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- Commit messages are checked against Conventional Commits, on your machine and in CI. git-cliff needs the format. See [Commit message check](#commit-message-check).
- With a global `core.hooksPath`, add a `commit-msg` hook. The lines are in [First-time setup](#first-time-setup-after-generation).
- Dependabot writes `ci(deps): ...` and `chore(deps): ...`, so its pull requests pass the check.
- CI tests Python 3.14 and 3.15 too. See [Python versions](#python-versions).
- The package ships `py.typed`. Other projects' type checkers now use its type hints. See [Typed package](#typed-package).
- `.editorconfig` gives every editor 2-space indent and the other basics. See [Editor settings](#editor-settings).
- From a review of the stack: action pinning and docstring rules were already covered. A task runner and optional test tools went to [TODO](#todo).

### 2026-12-02 — CI for initi8 itself

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - **2026-12-02 — CI for initi8 itself**
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- initi8 now runs the checks it gives its projects: ruff, ty, zizmor, gitleaks, and pre-commit at the root. See [Checks for initi8 itself](#checks-for-initi8-itself).
- CI generates five test projects with different options, and runs each project's checks. A broken template now fails in initi8, not in a new project.
- Dependabot updates the actions pinned in the template's workflows.
- The first run found small things, now fixed: two quoting issues in `markdown_toc.py`, an import order and a long line in the hook. The Copilot commit instruction is now two short lines.
- To start: run `uv sync` in your initi8 clone.

### 2026-12-02 — mirror checklist

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - **2026-12-02 — mirror checklist**
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- TODO note: how to mark the old host as a read-only mirror when the template moves. Git has no setting for a repo's home, so the platform settings and the README say it. See [Moving between hosts](#moving-between-hosts).

### 2026-12-02 — publishing ideas

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - **2026-12-02 — publishing ideas**
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- TODO: a publishing skeleton where every target ships switched off, project types, registries, marketplaces and app stores. See [Publishing targets](#publishing-targets) and [Project types](#project-types).
- TODO: moving the template and its projects between Git hosts. See [Moving between hosts](#moving-between-hosts).

### 2026-12-02 — one Contents box open at a time

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - **2026-12-02 — one Contents box open at a time**
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- All Contents boxes share a name, so opening one closes the others. Moving around the page no longer leaves open boxes behind.

### 2026-12-02 — Contents box under every heading

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - **2026-12-02 — Contents box under every heading**
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- With a `[TOC]` tag in a file, every `##` and `###` heading also gets a small collapsed Contents box: the main sections, and the subsections of the current one. See [Table of contents](#table-of-contents).
- This README uses it. The per-heading lists added earlier are gone, since every heading now has a box.

### 2026-12-02 — zizmor-action

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - **2026-12-02 — zizmor-action**
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- CI runs zizmor through the official [zizmor-action](https://github.com/zizmorcore/zizmor-action) instead of our own step. Findings show up in the Security tab on public repos. See [Workflow security](#workflow-security).
- The pre-commit hook still runs zizmor locally.

### 2026-12-02 — tags at the end of headings

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - **2026-12-02 — tags at the end of headings**
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- `## Usage [TOC]` works too: the list goes right under the heading, and the tag leaves the heading. Before, the tag became part of the heading's name.

### 2026-12-02 — table of contents

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - **2026-12-02 — table of contents**
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- **Markdown TOC**: `[TOC]` or `[[_TOC_]]` becomes a table of contents on GitHub, kept up to date by a pre-commit hook and a workflow. See [Table of contents](#table-of-contents).
- This README has a generated Contents list.

### 2026-12-02 — license choice

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - **2026-12-02 — license choice**
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- **`license`** is now a choice of seven licenses, each with a one-line explanation in the prompt. See [License](#license).
- Fixed: the project always got the MIT text, whatever the answer was. Now `LICENSE` holds the chosen license.
- pyproject.toml uses the SPDX license id (`license = "MIT"`) instead of a classifier. hatchling 1.27 or newer.
- Proprietary projects can't be uploaded to PyPI by mistake.
- MIT projects see no change in `LICENSE`.
- README: `LICENSE` in the diagram of which file configures which tool, and a clearer checklist in [Maintaining this template](#maintaining-this-template).

### 2026-12-02 — Copilot commit messages

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - **2026-12-02 — Copilot commit messages**
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- New option **`copilot_commit_messages`**. See [Commit messages](#commit-messages).
- README: more Wikipedia links in the stack table. Tools without their own article link to the concept, like linting for ruff.

### 2026-12-02 — template updates and diagrams

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - **2026-12-02 — template updates and diagrams**
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- **Template update workflow**: every Monday it checks initi8 for changes and opens a pull request with them. See [Staying in sync with the template](#staying-in-sync-with-the-template).
- CI can also be started by hand or by another workflow (`workflow_dispatch`).
- README: [How it fits together](#how-it-fits-together), with diagrams of the layers, the configuration files, a project's lifetime, commit and push, and template updates.
- README: the stack table explains each tool in plain words and links to its home page, docs, GitHub and Wikipedia. cookiecutter is now listed.
- README: a note for global `core.hooksPath`, and a [TODO](#todo) list.
- Removed an extra blank line in `ci.yml` and `publish.yml`.

### 2026-12-02 — private folder

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - **2026-12-02 — private folder**
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- **`private/`** for one-off scripts and notes. Only its README is committed. See [Private folder](#private-folder).
- **VS Code runs a script in its own folder**, so output files land next to the script.

### 2026-12-02 — checks and security

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - **2026-12-02 — checks and security**
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- **ty** type checks in CI and pre-commit.
- **gitleaks** scans for secrets. Staged files on commit, full history in CI.
- **zizmor** lints the workflows. Its findings are fixed: actions pinned to SHAs, no kept checkout token, no cache in the publish workflow.
- **Coverage floor**: pytest fails under 80% coverage.
- **Dependabot cooldown**: 7 days before a new release is suggested.
- **uv cache** in CI, and outdated CI runs are cancelled.
- **setup-uv v10** installs Python. `actions/setup-python` is gone.
- New option **`use_integration_tests`**. See [Integration tests](#integration-tests).

### 2026-12-02 — Swedish spell checking

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - **2026-12-02 — Swedish spell checking**
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- New option **`spell_languages`**. See [Spell checking](#spell-checking).

### 2026-12-02 — Python 3.11, docstrings, doctests, Dependabot

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - **2026-12-02 — Python 3.11, docstrings, doctests, Dependabot**
  - [2026-12-01 — fixes](#2026-12-01--fixes)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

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

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
  - [2026-12-02 — TODO: boundaries for coding agents](#2026-12-02--todo-boundaries-for-coding-agents)
  - [2026-12-02 — TODO: .aiignore and secrets outside the project](#2026-12-02--todo-aiignore-and-secrets-outside-the-project)
  - [2026-12-02 — TODO: coding assistants, document mirroring, effort 1 to 5](#2026-12-02--todo-coding-assistants-document-mirroring-effort-1-to-5)
  - [2026-12-02 — template updates that can push](#2026-12-02--template-updates-that-can-push)
  - [2026-12-02 — fixes for the optional TOC](#2026-12-02--fixes-for-the-optional-toc)
  - [2026-12-02 — dependency check, system files, security policy, optional TOC](#2026-12-02--dependency-check-system-files-security-policy-optional-toc)
  - [2026-12-02 — releases](#2026-12-02--releases)
  - [2026-12-02 — tests for initi8 itself](#2026-12-02--tests-for-initi8-itself)
  - [2026-12-02 — changelog sections, TOC workflow race](#2026-12-02--changelog-sections-toc-workflow-race)
  - [2026-12-02 — class name from the import name](#2026-12-02--class-name-from-the-import-name)
  - [2026-12-02 — package names, Python versions, update test](#2026-12-02--package-names-python-versions-update-test)
  - [2026-12-02 — package check and release order](#2026-12-02--package-check-and-release-order)
  - [2026-12-02 — project layout](#2026-12-02--project-layout)
  - [2026-12-02 — commit message check, Python 3.14 and 3.15](#2026-12-02--commit-message-check-python-314-and-315)
  - [2026-12-02 — CI for initi8 itself](#2026-12-02--ci-for-initi8-itself)
  - [2026-12-02 — mirror checklist](#2026-12-02--mirror-checklist)
  - [2026-12-02 — publishing ideas](#2026-12-02--publishing-ideas)
  - [2026-12-02 — one Contents box open at a time](#2026-12-02--one-contents-box-open-at-a-time)
  - [2026-12-02 — Contents box under every heading](#2026-12-02--contents-box-under-every-heading)
  - [2026-12-02 — zizmor-action](#2026-12-02--zizmor-action)
  - [2026-12-02 — tags at the end of headings](#2026-12-02--tags-at-the-end-of-headings)
  - [2026-12-02 — table of contents](#2026-12-02--table-of-contents)
  - [2026-12-02 — license choice](#2026-12-02--license-choice)
  - [2026-12-02 — Copilot commit messages](#2026-12-02--copilot-commit-messages)
  - [2026-12-02 — template updates and diagrams](#2026-12-02--template-updates-and-diagrams)
  - [2026-12-02 — private folder](#2026-12-02--private-folder)
  - [2026-12-02 — checks and security](#2026-12-02--checks-and-security)
  - [2026-12-02 — Swedish spell checking](#2026-12-02--swedish-spell-checking)
  - [2026-12-02 — Python 3.11, docstrings, doctests, Dependabot](#2026-12-02--python-311-docstrings-doctests-dependabot)
  - **2026-12-01 — fixes**
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

- pyproject.toml is rendered. It was copied with the `{{ }}` placeholders left in.
- `pytest-cov` added. `addopts` used `--cov` without it.
- New variable **`class_name`**. The class was named after the slug, which isn't a valid class name with `-`.
- Starter tests instead of an empty test file.
- The template's `.ruff.toml` is removed from generated projects. It turned linting off.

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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- **TODO**
  - [Notes on the bigger ideas](#notes-on-the-bigger-ideas)
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->

Ideas for later. Priority: 1 blocking, 2 important, 3 nice to have, 4 future.
Effort: 1 about an hour, 2 about half a day, 3 a few days, 4 a week or two, 5 a month or more.
For both, 1 is the one to pick first: most important, or quickest.

| Priority | Effort | Idea | Why |
|----------|--------|------|-----|
| 2 | 1 | Release and pull request steps with `gh`: wait for CI with `gh run watch`, then release. `gh pr create --fill`, `gh pr checks --watch` and `gh pr merge --squash --delete-branch` for updates. As tasks for the task runner | The whole release, or a whole template update, becomes one command instead of a visit to the Actions tab. |
| 2 | 1 | An optional dev container: `use_devcontainer`, one `.devcontainer/devcontainer.json` with Python and uv | A boundary for coding agents: inside the container they only see the project, never your home folder or the secrets kept outside it. Also Codespaces and VS Code's "Reopen in Container", with every tool in place. Changes nothing when off, and leaves CI as it is. Do it before the Docker deployment option, so both share one base image. See [Shared environment](#shared-environment). |
| 2 | 2 | Setup checklist: `SETUP.md` built from the chosen options, a workflow that turns its steps into issues on the first push, and a `gh` setup script that does the steps with an API, closes their issues, and checks the rest | Every new project needs a few one-time settings, and missing one breaks things quietly. `SETUP.md` works on any host. Where a handler exists, its steps become issues that can be closed as done or as not planned. |
| 2 | 2 | Create the GitHub App from a manifest: a small script that opens the form with the permissions filled in, and stores the App's client ID and key as repo variables and secrets with `gh` | Today the App is created by hand, see [Automatically, every week](#automatically-every-week). With a manifest it's a few clicks, for you and for anyone else who uses initi8. |
| 2 | 2 | Push a template release to every project at once: after an initi8 release, a workflow lists the repos the App is installed on, and starts their Template update workflow | Projects get a release the same day, not on the next Monday. Needs the App. |
| 2 | 2 | Sync files from other repos: a list in the project, empty by default, of files to copy from other repos, like sweidentipy's test files from spar-upstream. Opens a pull request when one changes | Copies stay up to date without anyone remembering them. Private sources need the App or a token. |
| 2 | 2 | `docs/PROJECT.md`: purpose, features, architecture, decisions and references to standards and documentation. Plus `AGENTS.md`, which points every coding assistant to it, and the tool-specific files that link to it: `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md` | One description of the project, written together with the assistants over time. Every tool, and every person, starts from the same picture. |
| 2 | 2 | Secrets outside the project folder: a guide and a starting point for keeping keys, certificates and passwords in `~/.config/<project>/`, the macOS Keychain or 1Password, and loading them when the program runs. `.env` holds only paths and names | Anything in the project folder can be read by a coding assistant, ignore files and instructions or not. Out of the folder is the only reliable place. |
| 2 | 2 | Working with coding agents: a guide and a macOS script for a separate agent user. The script creates the user with `sysadminctl`, a shared projects folder with a group and an inherited ACL, and checks that your home folder and secret files are closed to other users. The guide covers running the agent as that user: `sudo -iu` in the terminal, or VS Code's Remote - SSH to `agent@localhost`, with its own Keychain and its own GitHub token | A boundary the operating system enforces, whatever command the agent runs. Users already work this way on macOS, Linux and Windows. Its own token can push branches and open pull requests, while a ruleset keeps it from merging. |
| 3 | 1 | Run the release from a tag push: create the GitHub release with git-cliff's notes automatically | One command instead of three for a release. With the GitHub App, the release it creates also starts the Publish workflow. One made with the built-in token doesn't. |
| 3 | 1 | `CONTRIBUTING.md` in generated projects | Tells others how to contribute, before the project goes public. `SECURITY.md` is done. |
| 3 | 1 | A task runner, like poethepoet in `pyproject.toml`: `uv run poe release` | One named command for the release steps. `uv run pre-commit run --all-files` already covers "check everything". poethepoet installs with the dev tools. just would need a separate install. |
| 3 | 1 | Turn on GitHub's own security features in the README checklist: secret scanning push protection, private vulnerability reporting, CodeQL | Free for public repos, and they cover more than gitleaks and pip-audit. |
| 3 | 1 | cspell in CI and pre-commit | Spelling is only checked in VS Code today. |
| 3 | 1 | import-linter, with a contract against circular imports. Layer contracts for bigger projects: interface, domain, persistence | Both layout guides warn about modules that import each other. ruff can't see the import graph. Fits with project sizes: a medium or complex project gets layer contracts. |
| 3 | 1 | Git submodules: a `gitsubmodule` entry for Dependabot, when the project has a `.gitmodules` | Dependabot already knows how to update submodules. It only needs the entry. |
| 3 | 1 | Standard README sections in generated projects: badges for CI, Python versions and license, Features, Configuration, Contributing and Security | A new project's README then has the usual parts from the start. |
| 3 | 1 | Auto-merge for template updates and Dependabot pull requests, once CI is green | Routine updates merge by themselves. Needs a ruleset that requires CI, so nothing merges on red. |
| 3 | 2 | Template update workflow: copy answers for new variables from a settings file | New variables get defaults in automatic updates today. |
| 3 | 2 | `container_registry` choice: ghcr (default), dockerhub with README sync, acr, ecr or gar | One place to pick where images go. See [Publishing targets](#publishing-targets). |
| 3 | 2 | Apply repo settings from CI: a second GitHub App, with the Administration permission, that does the setup steps on the first push | No setup script to run. A separate App, since Administration is a big permission to keep in the update App. |
| 3 | 2 | `.aiignore` as the one source of what coding assistants leave out, in `.gitignore` syntax. A pre-commit hook generates each tool's file from it: a marked block in `.cursorignore`, `.codeiumignore`, `.geminiignore` and `.aiexclude`, with a section below it for the tool's own lines that is never overwritten. For Claude Code, `Read()` deny rules in `.claude/settings.json`, tracked in `.claude/aiignore-managed.txt` so its other settings stay. A choice like `ai_tools` decides which files exist. CI fails when a generated part is out of date | One list instead of one per tool, and no drift between them. JetBrains and Qwen read `.aiignore` directly. Codex has no ignore file, and Copilot's exclusion is a repo setting, so the README says they aren't covered. This keeps noise out of the context. It is not a security boundary: assistants can still run commands that read any file. |
| 3 | 2 | An optional agent workflow for issues and pull requests, like `@claude` in an issue. Triggers limited to the repo owner, with the smallest permissions | An assistant can pick up an issue and open a pull request. Anyone who can write an issue could try to steer it, hence the limits. Off by default. |
| 3 | 2 | Mirroring external documents: a source list, empty by default, of OpenAPI files, PDFs, Excel sheets and pages. Converted to text with markitdown, and a pull request when one changes. Built on spar-upstream's experience | Changes in external specifications show up as diffs. The text is also good context for the assistants. |
| 3 | 3 | Project sizes: a `project_size` choice of simple, medium or complex | A small package shouldn't carry the structure of a big application, and a big one needs more than a small package. See [Project sizes](#project-sizes). |
| 3 | 3 | Migration paths from a smaller size to a bigger one | A project that starts small can grow without starting over. See [Growing a project](#growing-a-project). Depends on project sizes. |
| 3 | 3 | Deployment options: Docker, and Kubernetes or other targets | Services, like a FastAPI app, need an image and a way to run it. See [Deployment](#deployment). |
| 3 | 3 | One shared environment for development, CI and deployment, built on the dev container | The same container in CI on any platform, and as the base of the deployed image. Depends on the dev container. See [Shared environment](#shared-environment). |
| 3 | 3 | Publishing skeleton: every publish target ships switched off, with an instruction page. Turn one on with a secret and a repository variable | Adding a target becomes: follow the page, add the secret, flip the variable. No code changes. See [Publishing targets](#publishing-targets). |
| 3 | 3 | Project bootstrap with OpenTofu: GitHub repo settings, registry repository and cloud OIDC trust, created once | Automates the manual setup steps this README lists. See [Publishing targets](#publishing-targets). |
| 3 | 4 | Other Git platforms: GitLab, Azure Repos, Bitbucket | Not every organization uses GitHub. See [Other platforms](#other-platforms). |
| 3 | 4 | Project types as separate templates in this repo: Python package (today), container service, compose stack, OpenTofu module | A compose stack or an OpenTofu module isn't a Python package, but shares the same CI, security and README conventions. See [Project types](#project-types). |
| 4 | 1 | API reference from the docstrings with mkdocstrings, and a docs build in CI | The Google docstrings are already there. |
| 4 | 1 | Optional test tools: hypothesis for property-based tests, pytest-xdist for parallel tests | Only for projects with complex data or slow tests. Add them in the project that needs them first. |
| 4 | 2 | Fleet housekeeping with the App: the same labels in every repo, stale branches removed, one overview of open security alerts | Saves doing the same chores per repo, once there are many. |
| 4 | 3 | Marketplace kits for Azure, AWS and Google Cloud: the artifacts and a checklist | Marketplaces need a business account and a review, so only the preparation can be automated. See [Publishing targets](#publishing-targets). |
| 4 | 3 | VM appliances: Packer builds, Vagrant boxes in a box registry | For full virtual machines, not packages. Dev containers cover development environments. |
| 4 | 3 | A FastAPI service option: app factory, settings from `.env`, health endpoint, uvicorn setup, API tests and an OpenAPI schema check | The skeleton every API service needs, whatever it does. Build the first real API in a project (sweidentipy's SPAR API), then move only the generic parts here. Builds on project sizes and Docker deployment. |
| 4 | 5 | Moving between Git hosts: the template and its projects can each move between GitHub, GitLab, Bitbucket and Azure Repos, and projects follow the template to its new home | A template collection that works on any host, and moves without breaking its projects. See [Moving between hosts](#moving-between-hosts). Depends on `git_platform`. |
| 4 | 5 | Cloud deployment targets as OpenTofu modules: Azure, AWS, Google Cloud, OpenStack | One language for every cloud. See [Deployment](#deployment). |
| 4 | 5 | App store targets for templates in other languages: Apple App Store, Google Play, Microsoft Store | Same skeleton: an API key or service account, an upload step, an instruction page. See [Publishing targets](#publishing-targets). |

### Notes on the bigger ideas

<!-- TOC section: generated. Edit the headings, not this list. -->
<details name="toc">
<summary>Contents</summary>

- [Contents](#contents)
- [Stack](#stack)
- [How it fits together](#how-it-fits-together)
- [Usage](#usage)
- [Project layout](#project-layout)
- [Checks in a generated project](#checks-in-a-generated-project)
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
  - **Notes on the bigger ideas**
- [Maintaining this template](#maintaining-this-template)

</details>
<!-- TOC end -->


#### Project sizes


One choice that decides the structure, not the quality bar.
All sizes keep the same checks: ruff, ty, tests, gitleaks and the rest.

- **simple:** one package, one module, tests. For a small library or a tool.
- **medium:** subpackages, an integration test folder and docs. Like sweidentipy today.
- **complex:** layers for domain, services and API, settings handling, deployment files and more CI jobs.

The post-gen hook already removes files for options that are off. The sizes would work the same way.

#### Growing a project


cruft can already do half of this.
`uvx cruft update --variables-to-update '{"project_size": "medium"}'` renders the template with the new answer, so the new structure's files arrive as a normal template update.
What cruft can't do is move your own code into the new structure, because it only knows the template's files.
That part needs a migration script per step, for example `simple → medium`, that moves modules and fixes imports.
Each script would be tested in initi8's own CI, on a generated project of the smaller size.

#### Shared environment


Development, CI and deployment all need an environment: an OS, Python, uv and system libraries.
The [dev container](https://containers.dev) standard describes it once, in `.devcontainer/devcontainer.json`.
VS Code opens it locally.
CI runs inside it: the [devcontainers/ci](https://github.com/devcontainers/ci) action on GitHub, a task on Azure DevOps, and the [devcontainer CLI](https://github.com/devcontainers/cli) on any other platform that runs Docker.
Dependabot keeps its features and base images up to date.

One Dockerfile with three stages, all from the same base:

```mermaid
flowchart LR
  base["base<br>OS, uv, Python"]:::stage
  dev["dev<br>adds the dev tools"]:::stage
  runtime["runtime<br>only the installed app"]:::stage
  base --> dev
  base --> runtime
  dev --> vscode("VS Code<br>local work"):::tool
  dev --> ci{{"CI<br>any platform"}}:::service
  runtime --> deploy{{"Deployment<br>compose, Kubernetes"}}:::service

  classDef stage fill:#fef9c3,stroke:#a16207,color:#0b1220
  classDef tool fill:#dbeafe,stroke:#1e40af,color:#0b1220
  classDef service fill:#dcfce7,stroke:#15803d,color:#0b1220
```

Per project size:

- **simple:** no container. `uv.lock` already pins Python and every package, so CI on a plain runner gives the same result.
- **medium:** a dev container that local work and CI share. Worth it once the project needs something outside Python, like a specific OpenSSL.
- **complex:** the three-stage Dockerfile for dev, CI and deployment, plus Score for compose and Kubernetes.

Watch out for:

- Building the image in every CI run is slow. Pre-build it, push it to a registry like GHCR, and let CI pull it.
- Macs with Apple Silicon are ARM, most CI runners are x86. Build the image for both.
- Several Python versions need one image per version, or uv installing them inside one image.

#### Deployment


Deployment files solve different layers. Most projects need only the first one or two.

| Layer | File | Tool |
|-------|------|------|
| Build the program into an image | `Dockerfile` | [Docker](https://docs.docker.com) or [Podman](https://podman.io). The image format ([OCI](https://opencontainers.org)) runs almost anywhere |
| Describe the service once, for any platform | `score.yaml` | [Score](https://score.dev), a CNCF Sandbox project |
| Run several containers on one machine | `compose.yaml` | Docker Compose. Generated from `score.yaml` by score-compose |
| Run on a cluster | Kubernetes manifests | [Kubernetes](https://kubernetes.io). Generated from `score.yaml` by score-k8s |
| Create the infrastructure itself | `*.tf` | [OpenTofu](https://opentofu.org), the open fork of Terraform under the Linux Foundation |
| A development environment | `.devcontainer/devcontainer.json` | [Dev containers](https://containers.dev). Has mostly replaced Vagrant for this |

A `deployment` choice could follow the project sizes:

- **none:** a library, nothing to deploy.
- **docker:** a `Dockerfile` that builds with uv in two stages, and a workflow that builds the image, scans it and pushes it to a registry.
- **score:** the docker files plus `score.yaml`. Compose and Kubernetes files are generated from it, not written by hand.
- OpenTofu as a separate, later option, for projects that also create their own infrastructure.

This fits best together with the FastAPI service option, since a service is what usually gets deployed.
The `runtime` stage in [Shared environment](#shared-environment) is the image that gets deployed.

#### Other platforms


No single format covers CI, pull requests, issues, labels and wikis on every platform.
Issues, labels and wikis mostly live in the platform's database, not in the repo.
The way to get close: put the logic in something portable, and make each platform's own files thin wrappers around it.

| Feature | Portable part | Per platform |
|---------|---------------|--------------|
| CI | One command does the checks: `uv run pre-commit run --all-files` and `uv run pip-audit`. For bigger pipelines, [Dagger](https://dagger.io), which runs the same pipeline code on any CI | A short wrapper file that says when to run it |
| Dependency updates | [Renovate](https://docs.renovatebot.com) instead of Dependabot. It works on GitHub, GitLab, Bitbucket, Azure DevOps, Gitea and Forgejo | Renovate's setup on that platform |
| Issue and PR templates | The text | The folder, like `.github/ISSUE_TEMPLATE/` or `.gitlab/issue_templates/` |
| Labels | A `labels.yml` in the repo | A small sync script or workflow |
| Wiki | Docs in the repo, in `docs/` with mkdocs. They move with the code and get reviewed in pull requests | Nothing |

Forgejo and Gitea come closest to reading GitHub's files directly.
Forgejo falls back to `.github/workflows/`, but its Actions are familiar rather than compatible. For example, it ignores `permissions`.
zizmor only checks GitHub workflows, so other platforms need another way to lint their pipelines.

Suggested order:

1. Make the CI files thin wrappers around one portable command. With a [shared environment](#shared-environment), the command runs inside the same container everywhere.
2. A Renovate option.
3. A `git_platform` choice that generates each platform's wrappers, templates and label sync. Start with the platform that is actually needed.

#### Moving between hosts

When a repo is mirrored to another host, every commit keeps its hash.
So the commit in a project's `.cruft.json` stays valid on the new host. Only the URL changes.

- **A project on one host, the template on another:** works today. cruft takes any git URL.
- **Moving the template:** `cookiecutter.json` gets a private variable with the template's home, like `"_template_home": "https://bitbucket.org/…/initi8"`. The Template update workflow compares it with the URL in `.cruft.json`, and switches the URL in its pull request when they differ. Moving initi8 means changing that one line.
- **The grace period:** the old host stays as a mirror. GitLab mirrors to other hosts natively, and from GitHub a small workflow can push to another remote. Projects that haven't updated yet keep working. Retire the old host when none point there.
- **Moving a project:** `uvx cruft update --variables-to-update '{"git_platform": "gitlab"}'` swaps the GitHub workflows for GitLab's pipeline files in one reviewable change. `markdown_toc.py --restore` turns the generated lists back into tags that GitLab renders itself. Issues and pull requests move with the platforms' own import tools.
- **Marking the old home as a mirror:** git has no setting for a repo's true home. `origin` is only a local name in `.git/config`, and it's never pushed or cloned. So the platform and the README say it instead:
  - Turn off pull requests, issues and the wiki on the mirror. GitHub can turn off pull requests since [February 2026](https://github.blog/changelog/2026-02-13-new-repository-settings-for-configuring-pull-request-access/).
  - Put a banner at the top of the mirror's README and in the repo description: "Read-only mirror. The home is …".
  - Optional: a bridge that moves outside pull requests to the new home, like Go's [GerritBot](https://go.dev/doc/contribute#sending_a_change_github).
  - `_template_home` is the same statement for machines.
- **Safety:** a new template URL is a supply-chain risk, since every project starts pulling from it. Before switching, the workflow checks that the new URL contains the commit in `.cruft.json`. A repo that isn't a real copy of the history can't pass.

```mermaid
flowchart LR
  old{{"initi8 on GitHub<br>mirror during the grace period"}}:::service
  new{{"initi8 on Bitbucket<br>the new home"}}:::service
  wf{{"Template update workflow<br>in each project"}}:::service
  cj[".cruft.json<br>template URL and commit"]:::file

  new -- "mirror" --> old
  wf -- "reads _template_home" --> new
  wf -- "checks the commit exists there" --> new
  wf -- "switches the URL in its pull request" --> cj

  classDef file fill:#fef9c3,stroke:#a16207,color:#0b1220
  classDef service fill:#dcfce7,stroke:#15803d,color:#0b1220
```

#### Publishing targets

Every target ships with every generated project, switched off.
Turning one on takes no code changes:

1. Read its page in `docs/publishing/`, like `docs/publishing/dockerhub.md`. It says which account to create, where to connect it, and what to name the secret.
2. Add the secret under Settings → Secrets and variables → Actions → Secrets. Skip this where the target supports OIDC, like PyPI's trusted publishing.
3. Set the repository variable, like `PUBLISH_DOCKERHUB` = `true`, under the Variables tab next to it.

Each target's job checks its variable, like `if: vars.PUBLISH_DOCKERHUB == 'true'`, so a target that is off is skipped, not failed.

| Kind | Targets | Can be automated |
|------|---------|------------------|
| Package registries | PyPI (today), npm, crates.io | Fully. Often OIDC, no secret |
| Container registries | GHCR (default, no setup), Docker Hub with the README synced to its page, Azure ACR, AWS ECR, Google Artifact Registry | Fully. GHCR uses the workflow's own token |
| Module registries | OpenTofu and Terraform registries | Releases fully. A module is added once by submitting an issue, then every git tag is a version |
| Cloud marketplaces | Azure, AWS, Google Cloud | Only the preparation. Listing needs a business account, an offer type and a review. Offers use the cloud's own format, like ARM or Bicep on Azure |
| App stores | Apple App Store, Google Play, Microsoft Store | The upload. Accounts, store listings and reviews stay manual |

A one-time **bootstrap** with OpenTofu could create the outside half of each target: the registry repository, the cloud's OIDC trust for this repo, and the GitHub repo settings this README asks you to set by hand.

#### Project types

A compose stack, an OpenTofu module or a container service isn't a Python package.
They would be separate templates, side by side in this repo, sharing the same CI, security and README conventions.
cookiecutter and cruft support several templates in one repo. `.cruft.json` remembers which one a project came from, in its `directory` field.
An OpenTofu module template would follow the registry's rules from the start: a repo named `terraform-<target>-<name>`, the standard layout and version tags.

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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- **Maintaining this template**
  - [Releasing initi8](#releasing-initi8)
  - [Checks for initi8 itself](#checks-for-initi8-itself)

</details>
<!-- TOC end -->


A new Python version: change `_python_newest` in `cookiecutter.json`. CI, the classifiers and the pre-generation check follow.

Never edit `{{cookiecutter.project_slug}}/.cruft.json`. It's only a placeholder. `cruft create` writes the real one.
If the template changes it, `cruft update` tries to patch every project's real `.cruft.json` and fails with a `.cruft.json.rej`. The update test in CI catches that.

Once, after cloning: run `uv sync`. It installs initi8's own dev tools, and pre-commit runs them on every commit.

When you change the template:

1. Push to a branch and open a pull request. CI generates test projects and runs their checks. See [Checks for initi8 itself](#checks-for-initi8-itself).
2. Update this README in the same change, not later:
   - A new tool: a row in [Stack](#stack), with links to its home page, docs, GitHub and Wikipedia. If Wikipedia has no article on the tool, link the concept.
   - A new tool, file or service: add it to the diagrams in [How it fits together](#how-it-fits-together), with the right shape.
   - A new option: a row in [Variables](#variables), and a section that explains the choices.
   - A new check: a row and a section in [Checks](#checks-in-a-generated-project).
3. Add an entry at the top of [What's new](#whats-new). Say what changed and why.
   Commit messages follow Conventional Commits here too. The commit-msg hook and CI check them.
4. Render the diagrams to check them, for example at [mermaid.live](https://mermaid.live).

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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)
  - **Releasing initi8**
  - [Checks for initi8 itself](#checks-for-initi8-itself)

</details>
<!-- TOC end -->

Projects only get released versions. A release is a tag, like `v0.19.0`, made the same way as in a generated project:

```bash
uv run bump-my-version bump minor
git push --follow-tags
```

`bump-my-version` raises the version in initi8's `pyproject.toml`, writes `CHANGELOG.md` with git-cliff, commits it as `chore(release): v0.19.0` and tags it.
The next Monday, every project's Template update workflow opens a pull request for it.

Which number to raise, from a project's point of view:

| Bump | When | Example |
|------|------|---------|
| `major` | A project may need work by hand after the update | A variable renamed or removed, a file moved |
| `minor` | New options, checks or files. The update merges by itself | A new CI job, a new variable with a default |
| `patch` | Fixes | A wrong setting, a broken link |

Release when a set of changes is done and CI is green, not after every commit.
Add the "What's new" entries before the release, so they are in it.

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
- [Private folder](#private-folder)
- [Integration tests](#integration-tests)
- [Spell checking](#spell-checking)
- [License](#license)
- [Table of contents](#table-of-contents)
- [Commit messages](#commit-messages)
- [Release workflow](#release-workflow)
- [Staying in sync with the template](#staying-in-sync-with-the-template)
- [What's new](#whats-new)
- [TODO](#todo)
- [Maintaining this template](#maintaining-this-template)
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
- The tables of contents in this README.
- A check that the two copies of `markdown_toc.py` are the same. One is for this README, the other ships in the template.
- gitleaks on the staged files.
- No macOS or Windows system files.

**On every push and pull request**, through `.github/workflows/ci.yml` at the root:

- The same lint, type, test and copy checks.
- The diagrams job. It renders every Mermaid diagram in this README with mermaid-cli. A diagram GitHub can't draw fails here.
- gitleaks on all of git history.
- zizmor through zizmor-action. Findings show up in the Security tab.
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
| everything on | 3.15 | Apache-2.0, mkdocs, integration tests, Swedish, no Copilot instructions |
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
  - the Python versions in CI and the classifiers follow `python_requires`.
- `test_readme.py` checks this README: the tables of contents are up to date, every link to a heading has a heading, and every link to a file has a file.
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
