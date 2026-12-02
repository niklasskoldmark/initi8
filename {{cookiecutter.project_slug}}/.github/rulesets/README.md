# Rulesets

Branch rules for GitHub, as JSON. `scripts/setup.sh` creates them on the repo, in the auto-merge step of `SETUP.md`.

- `ci-passed.json`: the default branch only takes changes that passed the "CI passed" check in `ci.yml`.
  - `integration_id` 15368 is GitHub Actions, so only a workflow can report that check.
  - Admins bypass it (`RepositoryRole` 5), so `scripts/ship.sh` and `scripts/release.sh` can still push to main.

To change a ruleset, change it here, and then on GitHub: Settings → Rules → Rulesets. `setup.sh` only creates a missing one.
