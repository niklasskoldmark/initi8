# Roadmap

What initi8 might do next. Moved out of the README to keep it short.
When an idea is done, its row goes, and the release notes in `docs/releases/` say what changed.

## Where we left off

Updated 2026-12-03. Replace this section when work picks up again.

**initi8**

- Released: v0.37.2. A project with the GitHub App gets each release as a pull request right away. It auto-merges once CI passes.
- Next, in order:
  1. R46: auto-merge leaves the `template-update` branch behind, and the next update stops at it. Blocks the automatic updates.
  2. R44 and R45: two small fixes found on the way.
  3. R18: write the design of the mirror template, from [Mirror template](#mirror-template-r18). Then split the template folder into a shared core and the Python package.
  4. Rebuild spar-upstream from the mirror template.

**sweidentipy**

- On v0.37.1. Its v0.37.2 update stopped at the leftover `template-update` branch (R46). The branch was deleted by hand, and `delete_branch_on_merge` turned on, so the next update should go through and auto-merge.
- Auto-merge is on. File sync copies the SPAR schemas and test files from spar-upstream into `tests/data/spar`.
- Its own dependencies are extras: run `uv sync --all-extras` there, not `uv sync`.
- Open: issue #24, whether File sync replaces `testdata/fetch.py`.
- After v0.37.2: `.github/sync-files.toml` can leave `ignorePaths` in its `cspell.config.yaml`.

**spar-upstream**

- `.DS_Store` removed and ignored. Otherwise as before, until R18 rebuilds it.

## Ideas

Each idea has an ID, like R7, to refer to it in conversations, issues and commit messages. An ID never changes and is never reused. A new idea gets the next free number, wherever it lands in the table.
For both priority and effort, 1 is the one to pick first: most important, or quickest.

**Priority**

1. Blocking
2. Important
3. Nice to have
4. Future
5. Ice box: kept, but not planned

**Effort**

1. About an hour
2. About half a day
3. A few days
4. A week or two
5. A month or more

| ID | Priority | Effort | Idea | Why |
|----|----------|--------|------|-----|
| R46 | 2 | 1 | Auto-merge leaves the `template-update` branch behind, and the next Template update stops at it. The auto-merge setup step turns on `delete_branch_on_merge`. The Template update workflow deletes the branch when its pull request is already merged or closed | Found right after the first auto-merged update: the next release's update never opened. |
| R44 | 3 | 1 | `wait_for_ci.sh` only waits for a run that started after it was called. Today it takes any run of the current commit, so after `gh workflow run` on a commit with an earlier run, it returns that one | It returned an old Template update run in sweidentipy, and the next step read an old pull request. |
| R45 | 3 | 1 | Projects with extras: the docs and scripts say `uv sync --all-extras`, or `[tool.uv]` makes the extras part of the default sync | Plain `uv sync` removes the extras' packages. In sweidentipy that removed zeep and sqlmodel, and ty and pytest failed in pre-commit. |
| R13 | 3 | 2 | Template update workflow: copy answers for new variables from a settings file | New variables get defaults in automatic updates today. |
| R14 | 3 | 2 | `container_registry` choice: ghcr (default), dockerhub with README sync, acr, ecr or gar | One place to pick where images go. See [Publishing targets](#publishing-targets). |
| R15 | 3 | 2 | Apply repo settings from CI: a second GitHub App, with the Administration permission, that does the setup steps on the first push | No setup script to run. A separate App, since Administration is a big permission to keep in the update App. |
| R16 | 3 | 2 | `.aiignore` as the one source of what coding assistants leave out, in `.gitignore` syntax. A pre-commit hook generates each tool's file from it: a marked block in `.cursorignore`, `.codeiumignore`, `.geminiignore` and `.aiexclude`, with a section below it for the tool's own lines that is never overwritten. For Claude Code, `Read()` deny rules in `.claude/settings.json`, tracked in `.claude/aiignore-managed.txt` so its other settings stay. A choice like `ai_tools` decides which files exist. CI fails when a generated part is out of date | One list instead of one per tool, and no drift between them. JetBrains and Qwen read `.aiignore` directly. Codex has no ignore file, and Copilot's exclusion is a repo setting, so the README says they aren't covered. This keeps noise out of the context. It is not a security boundary: assistants can still run commands that read any file. |
| R17 | 3 | 2 | An optional agent workflow for issues and pull requests, like `@claude` in an issue. Triggers limited to the repo owner, with the smallest permissions | An assistant can pick up an issue and open a pull request. Anyone who can write an issue could try to steer it, hence the limits. Off by default. |
| R19 | 3 | 2 | `api` choice: none (default) or fastapi. App factory, settings from `.env`, health endpoint, uvicorn, API tests with httpx, and an OpenAPI schema check. Uses the SQLModel models when `database` is on | The skeleton for services. Builds on the database choice instead of its own models. |
| R20 | 3 | 2 | Supabase in the dev container: a `supabase/` folder with migrations, and the local stack started with the Supabase CLI. SQLModel gets the Postgres URL | A service, not a library, so it belongs with the dev container, not the Python options. |
| R21 | 3 | 3 | Project sizes: a `project_size` choice of simple, medium or complex | A small package shouldn't carry the structure of a big application, and a big one needs more than a small package. See [Project sizes](#project-sizes). |
| R22 | 3 | 3 | Migration paths from a smaller size to a bigger one | A project that starts small can grow without starting over. See [Growing a project](#growing-a-project). Depends on project sizes. |
| R23 | 3 | 3 | Deployment options: Docker, and Kubernetes or other targets | Services, like a FastAPI app, need an image and a way to run it. See [Deployment](#deployment). |
| R24 | 3 | 3 | One shared environment for development, CI and deployment, built on the dev container | The same container in CI on any platform, and as the base of the deployed image. The dev container is done. Its `Dockerfile` becomes the `dev` stage. See [Shared environment](#shared-environment). |
| R25 | 3 | 3 | Publishing skeleton: every publish target ships switched off, with an instruction page. Turn one on with a secret and a repository variable | Adding a target becomes: follow the page, add the secret, flip the variable. No code changes. See [Publishing targets](#publishing-targets). |
| R26 | 3 | 3 | Project bootstrap with OpenTofu: GitHub repo settings, registry repository and cloud OIDC trust, created once | Automates the manual setup steps this README lists. See [Publishing targets](#publishing-targets). |
| R18 | 3 | 4 | A mirror template, working name cur8: the second template in this repo, for repos that watch external documents and specifications, like spar-upstream. A guided setup tries the sources first: fetch, find the values that change on every fetch, filter, convert. Only then it creates the repo, with its schedule, secrets and App. Changes arrive as pull requests, and projects take the files they need with File sync | Changes in external specifications show up as readable diffs, and the next mirror, like Apsis or Skolfederation, takes minutes to set up. spar-upstream is rebuilt from it first. See [Mirror template](#mirror-template-r18). |
| R27 | 3 | 4 | Other Git platforms: GitLab, Azure Repos, Bitbucket | Not every organization uses GitHub. See [Other platforms](#other-platforms). |
| R28 | 3 | 4 | Project types as separate templates in this repo, sharing one core: Python package (today), mirror (R18), container service, compose stack, OpenTofu module | A compose stack or an OpenTofu module isn't a Python package, but shares the same CI, security and README conventions. See [Project types](#project-types). |
| R29 | 4 | 1 | A task runner, like poethepoet in `pyproject.toml`, as short names for the scripts: `uv run poe release` | The scripts in `scripts/` already do the work. A task runner would only add shorter names, and a list of them with `uv run poe`. |
| R30 | 4 | 1 | API reference from the docstrings with mkdocstrings, and a docs build in CI | The Google docstrings are already there. |
| R31 | 4 | 1 | Optional test tools: hypothesis for property-based tests, pytest-xdist for parallel tests | Only for projects with complex data or slow tests. Add them in the project that needs them first. |
| R32 | 4 | 2 | Fleet housekeeping with the App: the same labels in every repo, stale branches removed, one overview of open security alerts | Saves doing the same chores per repo, once there are many. |
| R33 | 4 | 2 | dbt for transformations, as a `transform/` folder with dbt-duckdb, run after the dlt pipeline | Its own project layout and config. Only for projects with a transformation layer. |
| R34 | 4 | 3 | Marketplace kits for Azure, AWS and Google Cloud: the artifacts and a checklist | Marketplaces need a business account and a review, so only the preparation can be automated. See [Publishing targets](#publishing-targets). |
| R35 | 4 | 3 | VM appliances: Packer builds, Vagrant boxes in a box registry | For full virtual machines, not packages. Dev containers cover development environments. |
| R36 | 4 | 3 | Django as its own template, next to the package one | `manage.py`, settings and apps don't fit the package layout. Fits the row on project types as separate templates. |
| R43 | 4 | 3 | Investigate Copier, and maybe move to it from cookiecutter and cruft. Copier can apply several templates to one project, each with its own answers and updates. Compare it on: layering a shared core with a type template, updates and conflicts, `.rej` handling, migrating existing projects, and the maintenance of both | The templates share a core inside one repo for now. If that layering gets heavy, Copier is built for it. See [Project types](#project-types). |
| R37 | 4 | 5 | Moving between Git hosts: the template and its projects can each move between GitHub, GitLab, Bitbucket and Azure Repos, and projects follow the template to its new home | A template collection that works on any host, and moves without breaking its projects. See [Moving between hosts](#moving-between-hosts). Depends on `git_platform`. |
| R38 | 4 | 5 | Cloud deployment targets as OpenTofu modules: Azure, AWS, Google Cloud, OpenStack | One language for every cloud. See [Deployment](#deployment). |
| R39 | 4 | 5 | App store targets for templates in other languages: Apple App Store, Google Play, Microsoft Store | Same skeleton: an API key or service account, an upload step, an instruction page. See [Publishing targets](#publishing-targets). |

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

**Decided, 2026-12-02:** one repo, several templates, with a shared core. The core holds what every type needs: CI conventions, security checks, AGENTS.md, the setup checklist, template updates and File sync. A script keeps the core's files in sync between the template folders, and CI checks that they match. The mirror template (R18) comes first. If layering a core and a type gets heavy, Copier is the way out: R43.

### Mirror template (R18)

A template for repos that watch external documents: API specifications, XML schemas, PDF manuals and web pages. spar-upstream is the model, and it is rebuilt from this template first. Other candidates: the Apsis Pro API, Skolfederation and SS 12000. Working name: cur8. It curates sources, it doesn't copy them blindly.

**Decided so far, 2026-12-02:**

- One repo, several templates. The mirror template lives next to the Python package template in this repo. What both use moves into a shared core, kept in sync by a script and checked in CI, like the scripts copied into the template today. See [Project types](#project-types). Copier is R43.
- The repo name stays initi8. Names for the parts can come later.
- Generated mirror repos are private by default. Redistributing third-party texts and schemas can break copyright or terms of use.

**The guided setup.** The repo is created last, once the sources are known to work.

1. Pick the sources: a single file, a whole site, part of a site, several sites, or a mix.
2. Fetch once and check that it reaches each source. If it doesn't, work out the authentication.
3. Choose which parts to keep, and how to convert them: PDF to text, HTML to Markdown, a spreadsheet to CSV.
4. Fetch a few more times, and find the values that change on every fetch, like the current time or a new UUID in an example. Replace them with a placeholder, so a commit only happens when something real changed.
5. Find a cheaper way to see a change, if the source has one: an ETag, a Last-Modified date, a version number or a checksum file.
6. Decide what to pull out of the files, like test cases or descriptions of the properties.
7. Decide what a change leads to: a pull request, an issue, an artifact, or File sync into other projects.
8. Create the repo on GitHub, or another host, and set up the workflows, secrets and the App.

**Fetching:**

- Static pages with httpx and a parser, limited to the URL prefixes in the config.
- Pages built by JavaScript with Playwright, as an option. It's heavy, so only sites that need it get it.
- Specifications and files, like OpenAPI, XSD, WSDL, PDF, Excel and ZIP, downloaded as they are. Archives are unpacked next to the original, like spar-upstream's `.zip.d` folders.
- Polite by default: a User-Agent that names the repo, a delay between requests, and conditional requests, so an unchanged file isn't downloaded again.
- Authentication from secrets: a token or basic auth in a header, or a saved browser session for sites behind a login.

**Cleaning, before anything is committed:**

- HTML: remove scripts, styles, navigation, footers and form tokens, then convert to Markdown with markitdown.
- JSON and YAML: sorted keys and fixed formatting, so the order of the fields doesn't make a diff.
- The rules from setup step 4: a list of patterns per source, like UUIDs, timestamps and cache-busting query strings, each replaced with a placeholder.
- Tests for those rules, with dirty sample files, so a pattern never eats real content.

**Working locally:** a dry run that fetches into a cache once, then reruns the filters and rules on the cache. It prints a diff against the committed files, without touching git. That's how the rules are tuned without fetching again and again.

**Checks:** the same as every project gets, like ruff, zizmor, cspell and gitleaks, plus checks that each converted file still parses. Spelling skips the mirrored files: they are in the source's own words.

**When something changed:**

- A pull request with the diff, from the repo's own workflow step, like File sync's. Not `peter-evans/create-pull-request`: that was the first idea, before initi8 had its own.
- A short summary on top, where a tool exists: oasdiff for OpenAPI. A summary by an LLM is an option for later.
- Projects that need the files take them with File sync. sweidentipy already does that from spar-upstream.

**What spar-upstream taught us:**

- Media links carry IDs, like `media/tccjzplr/`, that change when a file is republished. The config should name a file by its page or title, and look the link up on each run.
- The PDFs are large, and each version is a new full copy in git. Keep the extracted text, and the PDFs only where they're needed.
- `.DS_Store` was committed there, since it wasn't made from initi8. The core's guards prevent that.
