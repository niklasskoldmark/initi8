# Unreleased

## Dev container

- New option `use_devcontainer`, off by default. `true` adds `.devcontainer/`: a Dockerfile with Debian and uv, `devcontainer.json`, and a setup script. VS Code's "Reopen in Container" and GitHub Codespaces use it. See [Dev container](../../README.md#dev-container).
- The container sees only the project folder, so a coding agent in it can't read your home folder. It has its own `.venv` in a Docker volume, so your Mac's `.venv` keeps working.
- Dependabot updates the Debian and uv images, and initi8's CI builds the container and runs the tests inside it.

Existing projects: nothing changes. To get the dev container: `uvx cruft update --variables-to-update '{"use_devcontainer": "true"}'`.
