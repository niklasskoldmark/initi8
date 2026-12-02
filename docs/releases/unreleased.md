# Unreleased

## Fixes

- `wait_for_ci.sh` waits up to 5 minutes for GitHub to start a run, instead of 2. When Actions is busy, a run can take that long to start. It prints a line every 30 seconds instead of every 2.

## Documentation

- Every workflow now starts with a comment that says what it does and when it runs. initi8's own CI comment lists all its jobs.
- The diagrams show the dev container: in the layers, the file-to-tool map, and as a choice in a project's setup step.
- TODO: a new priority, 5, for the ice box. The SQLModel recommendation and starting sub-projects with `dlt init`, `supabase init`, `dbt init` or `django-admin` moved there. The agent user idea is out of initi8.

Existing projects: the template update brings the new `wait_for_ci.sh` and the workflow comments. Nothing to do.
