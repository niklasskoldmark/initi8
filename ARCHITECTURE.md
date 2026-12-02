# Architecture

What initi8 is made of, how the parts work together, and why they are the way they are.
Read it first, whether you're a person or a coding assistant. The README has the details of each tool and option.

## Purpose

initi8 creates Python package projects that are ready to publish, and keeps them up to date afterwards.
A new project gets the checks, workflows and settings in one go. A template release reaches every project as a pull request.

## How a project fits together

New to this kind of setup? Start here. The diagrams go from the big picture to the details.

The diagrams use three kinds of boxes:

- **Blue, rounded:** a program you run, like ruff or uv.
- **Yellow, square:** a file or folder in the project.
- **Green, six-sided:** a service that runs on GitHub or PyPI.

### The layers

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
    scr["scripts/"]:::file
    agm["AGENTS.md<br>ARCHITECTURE.md"]:::file
    setupf["SETUP.md<br>one-time settings"]:::file
    dcf[".devcontainer/<br>optional"]:::file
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
    docker("Docker<br>optional, for the dev container"):::tool
  end

  subgraph gh["GitHub: services"]
    direction LR
    ci{{"CI workflow"}}:::service
    tu{{"Template update<br>workflow"}}:::service
    dep{{"Dependabot"}}:::service
    pub{{"Publish workflow"}}:::service
    relw{{"Release workflow"}}:::service
    toc{{"Markdown TOC<br>workflow"}}:::service
    am{{"Auto-merge<br>workflow"}}:::service
    fs{{"File sync<br>workflow"}}:::service
  end

  other{{"Other repos<br>optional"}}:::service

  pypi{{"PyPI"}}:::service

  tpl -- "cruft create<br>cruft update" --> proj
  mach -- "reads the config, checks the code" --> proj
  proj -- "git push" --> gh
  dep -- "pull request" --> proj
  tu -- "pull request" --> proj
  am -- "merges those two<br>once CI passed" --> proj
  other -- "files" --> fs -- "pull request" --> proj
  pub -- "on a version tag" --> pypi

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
- The Auto-merge workflow merges those pull requests once CI passed. It needs the auto-merge step in `SETUP.md`.
- The File sync workflow copies files from other repos, when `.github/sync-files.toml` lists any, and opens a pull request when one changed.
- The Publish workflow uploads a release to PyPI.

### Which file configures which tool

Most tools read their settings from `pyproject.toml`.
To change how a tool behaves, look there first.
The rest have their own small files.

```mermaid
flowchart LR
  pyp["pyproject.toml"]:::file
  pyp --> uv("uv"):::tool
  pyp --> hatch("hatchling"):::tool
  lic["LICENSE"]:::file --> hatch
  pyp -- "rules and conventions" --> ruff("ruff"):::tool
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
  rsf[".github/rulesets/"]:::file -- "scripts/setup.sh" --> rules{{"GitHub rulesets"}}:::service
  sft[".github/sync-files.toml"]:::file --> fsw{{"File sync workflow"}}:::service
  envf[".env and ~/.config/<br>names here, secrets outside"]:::file --> sets("settings.py<br>optional"):::tool
  dcj[".devcontainer/"]:::file --> devc{{"Docker, VS Code<br>and Codespaces"}}:::service
  agm["AGENTS.md<br>ARCHITECTURE.md"]:::file --> agents("coding assistants:<br>Claude Code, Codex, Copilot, Cursor"):::tool
  scr["scripts/"]:::file --> steps("check, ship, release,<br>template update"):::tool

  classDef tool fill:#dbeafe,stroke:#1e40af,color:#0b1220
  classDef file fill:#fef9c3,stroke:#a16207,color:#0b1220
  classDef service fill:#dcfce7,stroke:#15803d,color:#0b1220
  classDef step fill:#ffffff,stroke:#475569,color:#0b1220
```

### A project's lifetime

This is the loop you go through while working on a project.
The dotted arrows are changes that come to you as pull requests.

```mermaid
flowchart TB
  create["1. Create<br>uvx cruft create"]:::step
  setup["2. Set up<br>uv sync, pre-commit install<br>or Reopen in Container<br>scripts/setup.sh and SETUP.md"]:::step
  write["3. Write code<br>VS Code shows problems as you type"]:::step
  commit["4. Commit<br>pre-commit runs the checks"]:::step
  push["5. Push<br>scripts/ship.sh: push, then wait for CI"]:::step
  release["6. Release<br>scripts/release.sh: bump-my-version, git-cliff, push the tag"]:::step
  pypi{{"PyPI"}}:::service

  create --> setup --> write --> commit --> push
  commit -- "a check fails: fix it" --> write
  push -- "more work" --> write
  push -- "ready to ship" --> release --> pypi

  dep{{"Dependabot<br>every week"}}:::service
  tu{{"Template update workflow<br>every week"}}:::service
  am{{"Auto-merge workflow<br>once CI passed"}}:::service
  dep -. "pull request" .-> am
  tu -. "pull request" .-> am
  am -. "merge" .-> push
  fs{{"File sync workflow<br>every week"}}:::service
  fs -. "pull request" .-> push

  classDef tool fill:#dbeafe,stroke:#1e40af,color:#0b1220
  classDef file fill:#fef9c3,stroke:#a16207,color:#0b1220
  classDef service fill:#dcfce7,stroke:#15803d,color:#0b1220
  classDef step fill:#ffffff,stroke:#475569,color:#0b1220
```

- Steps 1 and 2 happen once per project. Step 2 also happens once per new machine.
- Steps 3 to 5 are the daily loop. Most problems are caught in step 3 or 4, before they reach GitHub.
- Step 6 happens when you want to publish a new version.
- A template update pull request can also come from `scripts/template-update.sh`, when you want the new release now instead of on Monday.
- The Auto-merge workflow merges the dotted pull requests once CI passed. A red one waits for you.

### What happens on a commit and a push

The same checks run twice: on your machine before a commit, and on GitHub after a push.
The local run catches problems early. The GitHub run makes sure nothing slips past, even with `git commit --no-verify`.

```mermaid
sequenceDiagram
  actor You
  participant PC as pre-commit
  participant GH as GitHub CI workflow
  participant PyPI

  You->>PC: git commit
  PC->>PC: ruff check and ruff format, with the conventions, like no import requests
  PC->>PC: ty
  PC->>PC: zizmor, if a workflow changed
  PC->>PC: cspell on the changed text files
  PC->>PC: import-linter, if a Python file changed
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

  You->>GH: git push, or scripts/ship.sh, which also waits for the result
  par test job, once per Python version, 3.11 to 3.15
    GH->>GH: ruff, ty, import-linter, pytest, pip-audit
  and package job
    GH->>GH: build, twine check, import the wheel alone
  and commits job
    GH->>GH: every new commit message and the PR title
  and security job
    GH->>GH: gitleaks on all history
  and spelling job
    GH->>GH: cspell on every text file
  and zizmor job
    GH->>GH: zizmor, findings as annotations. The Security tab gets them later, from the Code scanning workflow
  end
  GH->>GH: CI passed job: one result for all the jobs. The ruleset requires it on pull requests
  GH-->>You: green or red mark on the commit

  You->>GH: scripts/release.sh: bump, push the tag
  GH->>GH: Release workflow: the GitHub release, with git-cliff's notes
  GH->>PyPI: Publish workflow uploads the new version
```

### How template updates reach a project

```mermaid
sequenceDiagram
  participant T as initi8 (template)
  participant W as Template update workflow
  participant C as cruft
  participant P as Your project
  actor You

  Note over W: every Monday, right after an initi8 release, or Run workflow in the Actions tab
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
    C->>P: apply the difference on the branch template-update, except skipped files
    W->>P: template_blocks.py: update the marked blocks in skipped files, like AGENTS.md
    W->>P: commit, push, open a pull request. CI starts by itself
    P-->>You: pull request, listing any file that didn't merge
    alt CI passed, and auto-merge is set up
      W->>P: the Auto-merge workflow merges it
    else CI failed, or no auto-merge
      You->>P: review, fix those files, merge
    end
  else no credentials
    W->>P: open an issue with the commands for the release
    You->>P: scripts/template-update.sh: update, pull request, CI, merge
  end
```

The section [Staying in sync with the template](README.md#staying-in-sync-with-the-template) explains the commands, and how to set up the App or the token.

## initi8's own parts

The template is one part of initi8. These are the others, and how a project and a release come out of them.

```mermaid
flowchart LR
  q["cookiecutter.json<br>the questions"]:::file
  pre("pre_gen_project.py<br>checks the answers"):::tool
  tpl["the template folder<br>every file a project gets"]:::file
  post("post_gen_project.py<br>removes what wasn't chosen"):::tool
  proj["a new project"]:::file
  ci{{"initi8 CI<br>generates and updates test projects"}}:::service
  notes["docs/releases/<br>unreleased.md"]:::file
  rs("scripts/release.sh<br>bump-my-version"):::tool
  rel{{"Release workflow<br>GitHub Release"}}:::service
  upd{{"Template update<br>in each project"}}:::service

  q --> pre --> tpl --> post --> proj
  tpl -- "every push" --> ci
  notes --> rs -- "tag" --> rel
  rel -- "starts, with the App" --> upd
  upd -- "links to" --> rel

  classDef tool fill:#dbeafe,stroke:#1e40af,color:#0b1220
  classDef file fill:#fef9c3,stroke:#a16207,color:#0b1220
  classDef service fill:#dcfce7,stroke:#15803d,color:#0b1220
```

| Part | Where | What it does |
|------|-------|--------------|
| Questions | `cookiecutter.json` | The answers a project is made from, with defaults and prompts |
| Template | `{{cookiecutter.project_slug}}/` | Every file a project gets. Jinja fills in the answers |
| Answer check | `hooks/pre_gen_project.py` | Stops bad answers before any file is written |
| License texts | the template's `licenses/` | One text per license, and a guide to choosing. The hook copies the chosen one to `LICENSE` and removes the folder |
| Optional parts | `hooks/post_gen_project.py` | Removes or changes the parts an answer turned off. Keeps YAML free of Jinja |
| Release notes | `docs/releases/`, `.github/scripts/release_notes.py` | One file per release. The README's What's new and the GitHub Release are built from them |
| Tables of contents | `.github/scripts/markdown_toc.py` | Turns `[TOC]` into links, with a box under every heading. Shared with the template |
| initi8's scripts | `scripts/` | Check, ship and release initi8, and create a new project |
| CI | `.github/workflows/ci.yml` | Lints and tests initi8, generates projects with different answers, and updates an old project to the new commit |
| Release | `.github/workflows/release.yml` | Creates the GitHub Release when a version tag is pushed. Then starts the Template update in every project the App is installed on |
| Tests | `tests/` | The hooks, the README, and the two Python scripts |

## Flows

- **Create:** `cruft create` asks the questions, the pre-generation hook checks the answers, cookiecutter renders the template, and the post-generation hook removes what wasn't chosen. `.cruft.json` records the answers and the template commit.
- **Update:** `cruft update` renders the template at the new release with the same answers, and applies the difference to the project. The project's Template update workflow or `scripts/template-update.sh` does it on a branch, and merges it through a pull request.
- **Release:** `scripts/release.sh` waits for CI, then bump-my-version renames `unreleased.md` to the version, updates the README and `CHANGELOG.md`, commits and tags. The tag push starts the Release workflow, which starts the Template update in each project the App is installed on.

## Decisions

- **cruft on top of cookiecutter.** cookiecutter only creates. cruft also brings later template changes into existing projects.
- **Release notes as files in the repo.** GitHub Releases aren't part of git. A clone or a move to another host keeps the files and the tags.
- **A GitHub App or a token for template updates.** GitHub's built-in token can't change workflow files, and most template updates do.
- **One required check, "CI passed".** The ruleset requires a single job that needs all the others. A new CI job then needs no change on GitHub. Auto-merge waits for that check.
- **No Jinja in YAML that Dependabot reads.** Dependabot can't parse it. The post-generation hook cuts optional parts out instead.
- **Secrets outside the project folder.** Coding assistants can read the whole project, ignore files or not. Settings come from environment variables, `~/.config/` and the keychain, through pydantic-settings and keyring, instead of code of our own.
- **The template owns whole files or marked blocks, never text a project rewrote.** It writes the README and `ARCHITECTURE.md` once, then the project owns them. What the template keeps current goes in files it owns, like `CONTRIBUTING.md`, or in marked blocks, like the sections of `AGENTS.md`. cruft merges whole files, so the blocks have their own small script.
- **One script, two copies.** Scripts a project also needs are copied into the template. CI checks that the copies match.

## Lessons learned

Mistakes that got past the checks once. Each one is now guarded by a test or a check where that was possible. Read them before you change something similar.

| What went wrong | What to do instead | Guarded by |
|-----------------|--------------------|------------|
| A change to the template's `.cruft.json` gave every project a `.rej` file on update | Never edit it. It's a placeholder | The update job in CI |
| Jinja in `.pre-commit-config.yaml` broke Dependabot, which reads the template's YAML | Keep YAML plain. Cut optional parts out in `post_gen_project.py` | Dependabot's own runs |
| `hashFiles()` in a workflow can't see outside the checkout, so a check on a generated project failed | Check generated files with a shell step | The template job in CI |
| GitHub's built-in token can't push changes to workflow files, so automatic template updates failed | Use a GitHub App or a token, or open an issue with the commands | The Template update workflow's three levels |
| `~/.cookiecutterrc` on one machine changed what the tests generated | Generate with `default_config=True` in tests | `tests/conftest.py` |
| Untracked files and `.DS_Store` in a local clone ended up in the test projects | Copy only the files git tracks | `tests/conftest.py` |
| initi8's own table of contents workflow expanded the `[TOC]` in the template's README | Exclude the template folder from initi8's own Markdown tools | `test_template_readme_keeps_the_tag` |
| `gh run list --commit` found no run, so a wait never ended | Compare each run's commit yourself | `wait_for_ci.sh` |
| A release refused for missing notes left a changed `pyproject.toml` behind | Check before anything changes, in bump-my-version's `setup_hooks` | `release_notes.py check` |
| GitHub started a workflow run several minutes after the push, and the wait gave up | Wait up to 5 minutes, and say what to check | `wait_for_ci.sh` |
| The template kept editing a project's README, so every project that had written its own got a conflict on update | The template writes the README once. What it keeps current lives in files it owns, like `CONTRIBUTING.md`. Projects skip `README.md` on update | `--skip README.md` in `new-project.sh`, `test_contributing_holds_what_the_template_keeps_current` |
| Fixing a conflict in sweidentipy's `pyproject.toml` left a duplicate key. Another time, conflict markers were left in. ruff and VS Code couldn't read the file, and nothing stopped the commit | Check every commit for conflict markers, and that TOML and YAML still parse | pre-commit's `check-merge-conflict`, `check-toml` and `check-yaml` |
| `template-update.sh --continue` stopped at a file that was already fixed. git marks a file unmerged until it's added | Look for conflict markers left in the file, not at git's mark | `tests/test_scripts.py` |
| A Mermaid hexagon, `{{"..."}}`, in a template file is Jinja syntax, so cookiecutter replaced it and broke the diagram | Wrap it in `{% raw %}` and `{% endraw %}` | `test_architecture_md` |
| The new import cycle check failed sweidentipy's template update, on SQLModel tables that point at each other | Try a new check on a real project before releasing it. Imports under `TYPE_CHECKING` never run, so the check skips them | `test_import_rules_forbid_cycles_in_the_package` |
| A template update left `cspell.config.yaml.rej` in sweidentipy, and it was merged. The PR listed it, but nothing failed | Fail on any `.rej` file, in pre-commit and in CI | `test_rej_files_fail_ci_and_pre_commit` |
| The v0.37.1 line was added to sweidentipy's `pyproject.toml` by hand before its update. The template's version also had a comment line, so the update left a `.rej` | Don't apply a template change by hand. Wait for the update, or copy the template's lines exactly, comments included | The `.rej` check in pre-commit and CI |
| Private projects were named in this public repo: in lessons learned, release notes, commit messages and the roadmap | From now on, new text says "a project", and a private project's TODOs live in its own repo. A name that might become a brand, a domain or a PyPI package is never written here before it's secured. Existing mentions stay: rewriting history isn't worth it | This row, and `AGENTS.md` |

## Cleanup candidates

- `newest_release()` in the template's `scripts/template-update.sh` and the tag lookup in `scripts/new-project.sh` do the same thing. One shared script could serve both.
- The App token step, and the bot's git name and email, are in three of the template's workflows: Template update, Auto-merge and File sync. A local composite action in `.github/actions/` could hold them once.

## References

- [cookiecutter](https://cookiecutter.readthedocs.io) and [cruft](https://cruft.github.io/cruft/)
- [Conventional Commits](https://www.conventionalcommits.org) and [Semantic Versioning](https://semver.org)
- [AGENTS.md](https://agents.md) and [ARCHITECTURE.md](https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html)
