# Architecture

What initi8 is made of, how the parts work together, and why they are the way they are.
The README has the details and the diagrams. This file is the overview to read first.

## Purpose

initi8 creates Python package projects that are ready to publish, and keeps them up to date afterwards.
A new project gets the checks, workflows and settings in one go. A template release reaches every project as a pull request.

## Code map

| Part | Where | What it does |
|------|-------|--------------|
| Questions | `cookiecutter.json` | The answers a project is made from, with defaults and prompts |
| Template | `{{cookiecutter.project_slug}}/` | Every file a project gets. Jinja fills in the answers |
| Answer check | `hooks/pre_gen_project.py` | Stops bad answers before any file is written |
| Optional parts | `hooks/post_gen_project.py` | Removes or changes the parts an answer turned off. Keeps YAML free of Jinja |
| Release notes | `docs/releases/`, `.github/scripts/release_notes.py` | One file per release. The README's What's new and the GitHub Release are built from them |
| Tables of contents | `.github/scripts/markdown_toc.py` | Turns `[TOC]` into links, with a box under every heading. Shared with the template |
| initi8's scripts | `scripts/` | Check, ship and release initi8, and create a new project |
| CI | `.github/workflows/ci.yml` | Lints and tests initi8, generates projects with different answers, and updates an old project to the new commit |
| Release | `.github/workflows/release.yml` | Creates the GitHub Release when a version tag is pushed |
| Tests | `tests/` | The hooks, the README, and the two Python scripts |

## Flows

- **Create:** `cruft create` asks the questions, the pre-generation hook checks the answers, cookiecutter renders the template, and the post-generation hook removes what wasn't chosen. `.cruft.json` records the answers and the template commit.
- **Update:** `cruft update` renders the template at the new release with the same answers, and applies the difference to the project. The project's Template update workflow or `scripts/template-update.sh` does it on a branch, and merges it through a pull request.
- **Release:** `scripts/release.sh` waits for CI, then bump-my-version renames `unreleased.md` to the version, updates the README and `CHANGELOG.md`, commits and tags. The tag push starts the Release workflow.

## Decisions

- **cruft on top of cookiecutter.** cookiecutter only creates. cruft also brings later template changes into existing projects.
- **Release notes as files in the repo.** GitHub Releases aren't part of git. A clone or a move to another host keeps the files and the tags.
- **A GitHub App or a token for template updates.** GitHub's built-in token can't change workflow files, and most template updates do.
- **No Jinja in YAML that Dependabot reads.** Dependabot can't parse it. The post-generation hook cuts optional parts out instead.
- **One script, two copies.** Scripts a project also needs are copied into the template. CI checks that the copies match.

## Cleanup candidates

- `newest_release()` in the template's `scripts/template-update.sh` and the tag lookup in `scripts/new-project.sh` do the same thing. One shared script could serve both.
- The README is about 3,000 lines. Deep sections, like the notes on the bigger ideas, could move to `docs/`.

## References

- [cookiecutter](https://cookiecutter.readthedocs.io) and [cruft](https://cruft.github.io/cruft/)
- [Conventional Commits](https://www.conventionalcommits.org) and [Semantic Versioning](https://semver.org)
- [AGENTS.md](https://agents.md) and [ARCHITECTURE.md](https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html)
