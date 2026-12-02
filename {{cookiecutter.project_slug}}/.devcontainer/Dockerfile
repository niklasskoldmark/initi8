# The dev container's image: Debian with git, sudo and a user named vscode, plus uv.
# uv installs the Python version pyproject.toml asks for, the first time it syncs.
# Dependabot keeps both images up to date.
FROM ghcr.io/astral-sh/uv:0.13.12 AS uv

FROM mcr.microsoft.com/devcontainers/base:2-trixie
COPY --from=uv /uv /uvx /usr/local/bin/
