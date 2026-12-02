# Unreleased

## Fixes

- The spelling hook prints only the words it doesn't know, not a summary for every batch of files.
- `scripts/setup.sh` ends by saying what to do with NOT AVAILABLE steps, not only FALSE and MANUAL ones.

## The release from a tag push (R5)

- A pushed version tag now does the rest. A new Release workflow creates the GitHub release, with git-cliff's notes for that tag. The Publish workflow starts from the tag push too, instead of from the GitHub release. See [Release workflow](../../README.md#release-workflow).
- `scripts/release.sh` no longer runs `gh release create`. It waits for the Release workflow, and shows the release.
- The publish no longer depends on who created the release. A release made with GitHub's own token never started the Publish workflow.

## Import rules (R8)

- import-linter checks the imports between the package's modules, in pre-commit and CI. Every project starts with one rule: no import cycles. A bigger project can add layers. See [Import rules](../../README.md#import-rules).

## Git submodules (R9)

- `.github/dependabot.yml` has a `gitsubmodule` entry, commented out, and a pre-commit hook stops a commit that adds a `.gitmodules` file while the entry is still off. See [Git submodules](../../README.md#git-submodules).

## README sections (R10)

- A new project's README starts with a CI badge, a license badge, and the usual sections: Features, Install, Usage, Configuration, Contributing, Security, Changelog and License.
- Development is now called Contributing. It still links to `CONTRIBUTING.md`.
- Existing projects keep their README: template updates skip it. Copy the badges or sections you want from a new project.

## Auto-merge (R11)

- Dependabot's pull requests and the template update merge by themselves once CI is green. See [Auto-merge](../../README.md#auto-merge).
- CI has a last job, **CI passed**, that needs every other job. A ruleset in `.github/rulesets/` makes it required on the default branch. Admins bypass it.
- A new step in `SETUP.md`, "Auto-merge". `scripts/setup.sh` allows auto-merge and creates the ruleset. Rulesets on a private repo need a paid plan, so there it shows NOT AVAILABLE.
- Existing projects: `SETUP.md` is your own, so add this line yourself, then run `scripts/setup.sh`:
  `- [ ] **Auto-merge** (setup:auto-merge): Dependabot's and the template update's pull requests merge once "CI passed" is green.`

## A release reaches every project right away (R3)

- initi8's Release workflow starts the Template update workflow in every project the GitHub App is installed on, right after it creates the GitHub Release. Before, projects found a release on Monday.
- The Template update workflow also starts on the event `initi8-release`.
- Needs the App's credentials in initi8 too. See [Releasing initi8](../../README.md#releasing-initi8). Without them, nothing changes.

## File sync (R4)

- A new File sync workflow copies files from other repos, every Monday. It opens a pull request when a copy changed. See [File sync](../../README.md#file-sync).
- The list is `.github/sync-files.toml`, empty by default, so nothing happens until you add an entry.
- A private source needs the GitHub App installed on it. The workflow reads sources with a token that can only read.

Existing projects: the update changes `.pre-commit-config.yaml`, `scripts/setup.sh`, `scripts/release.sh` and the Publish workflow, and adds the Release workflow. The update also adds import-linter to the dev dependencies, and `[tool.importlinter]` to `pyproject.toml`. If the project has an import cycle, the check names the import to remove. PyPI's trusted publisher still matches: it checks the workflow's file name, not what starts it. It also adds the CI passed job to `ci.yml`, the Auto-merge workflow, and `.github/rulesets/`. `template-update.yml` gets the `initi8-release` event. The File sync workflow, its script and an empty `.github/sync-files.toml` are new.
