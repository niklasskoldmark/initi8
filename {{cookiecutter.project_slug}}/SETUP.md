# Setup

The one-time settings this project needs on GitHub. Tick a box when its step is done.

- `scripts/setup.sh` does the steps it can with `gh`, checks the rest, and ticks the boxes that are done.
- On every push that changes this file, the Setup workflow opens an issue for each open step, and closes it when the box is ticked. Close an issue as not planned to skip a step. It won't be opened again.

This file is the project's own: template updates skip it.

## Security

- [ ] **Dependabot alerts** (setup:dependabot-alerts): GitHub warns when a dependency has a known vulnerability. Settings → Advanced Security → Dependabot alerts. `scripts/setup.sh` turns it on.
- [ ] **Dependabot security updates** (setup:dependabot-security-updates): Dependabot opens a pull request that fixes a vulnerable dependency. Settings → Advanced Security → Dependabot security updates. `scripts/setup.sh` turns it on.
- [ ] **Private vulnerability reporting** (setup:vulnerability-reporting): lets people report a vulnerability privately, as `SECURITY.md` says. Public repos only. Settings → Advanced Security → Private vulnerability reporting. `scripts/setup.sh` turns it on.
- [ ] **Secret scanning push protection** (setup:push-protection): GitHub refuses a push with a token or key in it. Free for public repos. Settings → Advanced Security → Push protection. `scripts/setup.sh` turns it on where GitHub allows it.
- [ ] **CodeQL code scanning** (setup:codeql): GitHub analyzes the code for security bugs on every push and pull request, and shows them in the Security tab. Free for public repos. Settings → Advanced Security → CodeQL analysis → Default. `scripts/setup.sh` turns it on where GitHub allows it.

## Template updates

- [ ] **A GitHub App or a token for template updates** (setup:template-updates): without one, the weekly Template update workflow can only open an issue. GitHub's own token can't change workflow files. Run `scripts/github-app.sh`: it creates the App the first time, stores it in this repo, and opens the page to install it. `scripts/setup.sh` checks for the variable `TEMPLATE_UPDATE_APP_CLIENT_ID` or the secret `TEMPLATE_UPDATE_TOKEN`.

## Pull requests

- [ ] **Auto-merge** (setup:auto-merge): Dependabot's pull requests and the template update merge by themselves once the check "CI passed" is green. Needs auto-merge allowed, and the ruleset in `.github/rulesets` that requires the check. Admins bypass it, so `scripts/ship.sh` still pushes to main. Free for public repos. Settings → General → Allow auto-merge, and Settings → Rules → Rulesets. `scripts/setup.sh` does both where GitHub allows it.
{%- if cookiecutter.license != "Proprietary" %}

## Publishing

- [ ] **PyPI trusted publishing** (setup:pypi): the Publish workflow uploads releases to PyPI without a password. On pypi.org, add a trusted publisher: owner `{{cookiecutter.github_username}}`, repository `{{cookiecutter.project_slug}}`, workflow `publish.yml`, environment `pypi`. `scripts/setup.sh` creates the `pypi` environment on GitHub. The PyPI side is yours to do.
{%- endif %}
{%- if cookiecutter.use_mkdocs == "true" %}

## Documentation

- [ ] **GitHub Pages** (setup:pages): publishes the docs site. The Docs workflow pushes it to the `gh-pages` branch. After its first run: Settings → Pages → Deploy from a branch → `gh-pages`. `scripts/setup.sh` turns it on once the branch exists.
{%- endif %}
{%- if cookiecutter.use_integration_tests == "true" %}

## Integration tests

- [ ] **Secrets for the integration tests** (setup:integration-secrets): the Integration workflow reads the services' credentials from GitHub secrets. Add them with `gh secret set <NAME>`. Which ones depends on the tests in `tests/integration`.
{%- endif %}
