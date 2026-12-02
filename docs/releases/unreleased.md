# Unreleased

## Conventions

- Generated projects get a Conventions section in their README: httpx for HTTP, SQLModel for stored data, Pydantic and pydantic-settings at the edges, dataclasses for small internal values. See [Conventions](../../README.md#conventions).
- ruff now stops `import requests`, with a message to use httpx. A project that needs requests removes the line under `banned-api` in `pyproject.toml`, or adds `# noqa: TID251` to the import.
- TODO: `database` (SQLModel) and `data` (dlt and DuckDB) choices at priority 2, `api` (FastAPI) and Supabase in the dev container at 3, dbt and Django at 4.

Existing projects: after the update, run `uv run ruff check`. It lists any `import requests` to move to httpx.
