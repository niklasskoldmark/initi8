# Roadmap

What initi8 might do next. Moved out of the README to keep it short.
When an idea is done, its row goes, and the release notes in `docs/releases/` say what changed.

## Ideas
Ideas for later. Priority: 1 blocking, 2 important, 3 nice to have, 4 future, 5 ice box: kept, but not planned.
Effort: 1 about an hour, 2 about half a day, 3 a few days, 4 a week or two, 5 a month or more.
For both, 1 is the one to pick first: most important, or quickest.

| Priority | Effort | Idea | Why |
|----------|--------|------|-----|
| 2 | 2 | Setup checklist: `SETUP.md` built from the chosen options, a workflow that turns its steps into issues on the first push, and a `gh` setup script that does the steps with an API, closes their issues, and checks the rest | Every new project needs a few one-time settings, and missing one breaks things quietly. `SETUP.md` works on any host. Where a handler exists, its steps become issues that can be closed as done or as not planned. |
| 2 | 2 | Create the GitHub App from a manifest: a small script that opens the form with the permissions filled in, and stores the App's client ID and key as repo variables and secrets with `gh` | Today the App is created by hand, see [Automatically, every week](README.md#automatically-every-week). With a manifest it's a few clicks, for you and for anyone else who uses initi8. |
| 2 | 2 | Push a template release to every project at once: after an initi8 release, a workflow lists the repos the App is installed on, and starts their Template update workflow | Projects get a release the same day, not on the next Monday. Needs the App. |
| 2 | 2 | Sync files from other repos: a list in the project, empty by default, of files to copy from other repos, like sweidentipy's test files from spar-upstream. Opens a pull request when one changes | Copies stay up to date without anyone remembering them. Private sources need the App or a token. |
| 2 | 2 | Secrets outside the project folder: a guide and a starting point for keeping keys, certificates and passwords in `~/.config/<project>/`, the macOS Keychain or 1Password, and loading them when the program runs. `.env` holds only paths and names | Anything in the project folder can be read by a coding assistant, ignore files and instructions or not. Out of the folder is the only reliable place. |
| 3 | 1 | Run the release from a tag push: create the GitHub release with git-cliff's notes automatically | One command instead of three for a release. With the GitHub App, the release it creates also starts the Publish workflow. One made with the built-in token doesn't. |
| 3 | 1 | `CONTRIBUTING.md` in generated projects | Tells others how to contribute, before the project goes public. `SECURITY.md` is done. |
| 3 | 1 | Turn on GitHub's own security features in the README checklist: secret scanning push protection, private vulnerability reporting, CodeQL | Free for public repos, and they cover more than gitleaks and pip-audit. |
| 3 | 1 | cspell in CI and pre-commit | Spelling is only checked in VS Code today. |
| 3 | 1 | import-linter, with a contract against circular imports. Layer contracts for bigger projects: interface, domain, persistence | Both layout guides warn about modules that import each other. ruff can't see the import graph. Fits with project sizes: a medium or complex project gets layer contracts. |
| 3 | 1 | Git submodules: a `gitsubmodule` entry for Dependabot, when the project has a `.gitmodules` | Dependabot already knows how to update submodules. It only needs the entry. |
| 3 | 1 | Standard README sections in generated projects: badges for CI, Python versions and license, Features, Configuration, Contributing and Security | A new project's README then has the usual parts from the start. |
| 3 | 1 | Auto-merge for template updates and Dependabot pull requests, once CI is green | Routine updates merge by themselves. Needs a ruleset that requires CI, so nothing merges on red. |
| 3 | 1 | zizmor without the wait for the Security tab: upload findings only on main, or not at all in initi8 | The upload waits about three minutes for GitHub to process it, on every run, even with no findings. |
| 3 | 2 | Template update workflow: copy answers for new variables from a settings file | New variables get defaults in automatic updates today. |
| 3 | 2 | `container_registry` choice: ghcr (default), dockerhub with README sync, acr, ecr or gar | One place to pick where images go. See [Publishing targets](#publishing-targets). |
| 3 | 2 | Apply repo settings from CI: a second GitHub App, with the Administration permission, that does the setup steps on the first push | No setup script to run. A separate App, since Administration is a big permission to keep in the update App. |
| 3 | 2 | `.aiignore` as the one source of what coding assistants leave out, in `.gitignore` syntax. A pre-commit hook generates each tool's file from it: a marked block in `.cursorignore`, `.codeiumignore`, `.geminiignore` and `.aiexclude`, with a section below it for the tool's own lines that is never overwritten. For Claude Code, `Read()` deny rules in `.claude/settings.json`, tracked in `.claude/aiignore-managed.txt` so its other settings stay. A choice like `ai_tools` decides which files exist. CI fails when a generated part is out of date | One list instead of one per tool, and no drift between them. JetBrains and Qwen read `.aiignore` directly. Codex has no ignore file, and Copilot's exclusion is a repo setting, so the README says they aren't covered. This keeps noise out of the context. It is not a security boundary: assistants can still run commands that read any file. |
| 3 | 2 | An optional agent workflow for issues and pull requests, like `@claude` in an issue. Triggers limited to the repo owner, with the smallest permissions | An assistant can pick up an issue and open a pull request. Anyone who can write an issue could try to steer it, hence the limits. Off by default. |
| 3 | 2 | Mirroring external documents: a source list, empty by default, of OpenAPI files, PDFs, Excel sheets and pages. Converted to text with markitdown, and a pull request when one changes. Built on spar-upstream's experience | Changes in external specifications show up as diffs. The text is also good context for the assistants. |
| 3 | 2 | `api` choice: none (default) or fastapi. App factory, settings from `.env`, health endpoint, uvicorn, API tests with httpx, and an OpenAPI schema check. Uses the SQLModel models when `database` is on | The skeleton for services. Builds on the database choice instead of its own models. |
| 3 | 2 | Supabase in the dev container: a `supabase/` folder with migrations, and the local stack started with the Supabase CLI. SQLModel gets the Postgres URL | A service, not a library, so it belongs with the dev container, not the Python options. |
| 3 | 3 | Project sizes: a `project_size` choice of simple, medium or complex | A small package shouldn't carry the structure of a big application, and a big one needs more than a small package. See [Project sizes](#project-sizes). |
| 3 | 3 | Migration paths from a smaller size to a bigger one | A project that starts small can grow without starting over. See [Growing a project](#growing-a-project). Depends on project sizes. |
| 3 | 3 | Deployment options: Docker, and Kubernetes or other targets | Services, like a FastAPI app, need an image and a way to run it. See [Deployment](#deployment). |
| 3 | 3 | One shared environment for development, CI and deployment, built on the dev container | The same container in CI on any platform, and as the base of the deployed image. The dev container is done. Its `Dockerfile` becomes the `dev` stage. See [Shared environment](#shared-environment). |
| 3 | 3 | Publishing skeleton: every publish target ships switched off, with an instruction page. Turn one on with a secret and a repository variable | Adding a target becomes: follow the page, add the secret, flip the variable. No code changes. See [Publishing targets](#publishing-targets). |
| 3 | 3 | Project bootstrap with OpenTofu: GitHub repo settings, registry repository and cloud OIDC trust, created once | Automates the manual setup steps this README lists. See [Publishing targets](#publishing-targets). |
| 3 | 3 | Accepted issues that follow the repo, as a `meta` branch with its own history: issues, TODO, wiki pages, milestones and tasks as files. A script or the dev container checks it out next to the code with `git worktree add .meta meta`, so `git pull` brings both. Issues and the wiki on GitHub become synced views, with the same mechanism as releases and the setup checklist. Compare with git-issue's nested `.issues` repository and git-bug's own refs first | Reports arrive on the platform, but once accepted, an item is project knowledge. A branch moves with every clone and mirror, needs no server changes, and CI can ignore it, so meta commits never start the code checks. |
| 3 | 4 | Other Git platforms: GitLab, Azure Repos, Bitbucket | Not every organization uses GitHub. See [Other platforms](#other-platforms). |
| 3 | 4 | Project types as separate templates in this repo: Python package (today), container service, compose stack, OpenTofu module | A compose stack or an OpenTofu module isn't a Python package, but shares the same CI, security and README conventions. See [Project types](#project-types). |
| 4 | 1 | A task runner, like poethepoet in `pyproject.toml`, as short names for the scripts: `uv run poe release` | The scripts in `scripts/` already do the work. A task runner would only add shorter names, and a list of them with `uv run poe`. |
| 4 | 1 | API reference from the docstrings with mkdocstrings, and a docs build in CI | The Google docstrings are already there. |
| 4 | 1 | Optional test tools: hypothesis for property-based tests, pytest-xdist for parallel tests | Only for projects with complex data or slow tests. Add them in the project that needs them first. |
| 4 | 2 | Fleet housekeeping with the App: the same labels in every repo, stale branches removed, one overview of open security alerts | Saves doing the same chores per repo, once there are many. |
| 4 | 2 | dbt for transformations, as a `transform/` folder with dbt-duckdb, run after the dlt pipeline | Its own project layout and config. Only for projects with a transformation layer. |
| 4 | 3 | Marketplace kits for Azure, AWS and Google Cloud: the artifacts and a checklist | Marketplaces need a business account and a review, so only the preparation can be automated. See [Publishing targets](#publishing-targets). |
| 4 | 3 | VM appliances: Packer builds, Vagrant boxes in a box registry | For full virtual machines, not packages. Dev containers cover development environments. |
| 4 | 3 | Django as its own template, next to the package one | `manage.py`, settings and apps don't fit the package layout. Fits the row on project types as separate templates. |
| 4 | 5 | Moving between Git hosts: the template and its projects can each move between GitHub, GitLab, Bitbucket and Azure Repos, and projects follow the template to its new home | A template collection that works on any host, and moves without breaking its projects. See [Moving between hosts](#moving-between-hosts). Depends on `git_platform`. |
| 4 | 5 | Cloud deployment targets as OpenTofu modules: Azure, AWS, Google Cloud, OpenStack | One language for every cloud. See [Deployment](#deployment). |
| 4 | 5 | App store targets for templates in other languages: Apple App Store, Google Play, Microsoft Store | Same skeleton: an API key or service account, an upload step, an instruction page. See [Publishing targets](#publishing-targets). |
| 5 | 2 | A SQLModel recommendation: when a project starts to store or validate data with dataclasses or plain Pydantic, point it to SQLModel instead. As a hint in the Conventions, or a lint rule. Wait until SQLModel reaches 1.0 | SQLModel covers the table, the validation and the API schema in one class. Moving to it later costs more than starting with it. Pre-1.0, its breaking changes argue for waiting. |
| 5 | 2 | Start a sub-project from the setup: `dlt init`, `supabase init`, `dbt init` or `django-admin startproject`, run in the right folder when the project is created | Each tool already has its own init. initi8 only needs to run it in the right place, with the project's settings. |

## Notes on the bigger ideas


### Project sizes


One choice that decides the structure, not the quality bar.
All sizes keep the same checks: ruff, ty, tests, gitleaks and the rest.

- **simple:** one package, one module, tests. For a small library or a tool.
- **medium:** subpackages, an integration test folder and docs. Like sweidentipy today.
- **complex:** layers for domain, services and API, settings handling, deployment files and more CI jobs.

The post-gen hook already removes files for options that are off. The sizes would work the same way.

### Growing a project


cruft can already do half of this.
`uvx cruft update --variables-to-update '{"project_size": "medium"}'` renders the template with the new answer, so the new structure's files arrive as a normal template update.
What cruft can't do is move your own code into the new structure, because it only knows the template's files.
That part needs a migration script per step, for example `simple → medium`, that moves modules and fixes imports.
Each script would be tested in initi8's own CI, on a generated project of the smaller size.

### Shared environment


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

### Deployment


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

### Other platforms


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

### Moving between hosts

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

### Publishing targets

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

### Project types

A compose stack, an OpenTofu module or a container service isn't a Python package.
They would be separate templates, side by side in this repo, sharing the same CI, security and README conventions.
cookiecutter and cruft support several templates in one repo. `.cruft.json` remembers which one a project came from, in its `directory` field.
An OpenTofu module template would follow the registry's rules from the start: a repo named `terraform-<target>-<name>`, the standard layout and version tags.
