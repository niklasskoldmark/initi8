# Unreleased

## Secrets outside the project folder

- New option `use_settings`, off by default. `true` adds `src/<package>/settings.py`: a `Settings` class that reads each setting from the first place that has it. Environment variables, `.env`, a file in `~/.config/<project>/secrets/`, or the system's keychain through keyring. See [Secrets](../../README.md#secrets).
- Secrets are `SecretStr`, so they never show in logs. Tests replace the keychain and the secret files, and check the order.
- Other password managers connect without code if they can start a program with environment variables, like `op run` or `bws run`, or if they have a keyring backend. Otherwise a small source class in `settings.py`.
- Every project's `.gitignore` now keeps `.env` and `.env.*` out of git, except `.env.example`.
- `AGENTS.md`: never put secrets in `.env`. They live outside the project folder.

## One commit per topic

- `AGENTS.md` asks for one commit per topic. A new feature and a fix to an old one are two commits, each with its own message, even in one pull request.

Existing projects: the update adds the `.env` lines to `.gitignore`. Check that a `.env` you meant to commit isn't one. To get the settings: `uvx cruft update --variables-to-update '{"use_settings": "true"}'`.
