# Unreleased

## zizmor without the wait (R12)

- CI runs zizmor itself, and shows its findings as annotations on the run. A finding still fails the job. The job takes seconds instead of about three minutes, so `scripts/ship.sh` and `scripts/release.sh` are faster too. See [Workflow security](../../README.md#workflow-security).
- A new Code scanning workflow sends the findings to the Security tab on public repos: after a push to main that changes a workflow, and every Monday.
- initi8's own CI runs zizmor the same way, without the Security tab.

Existing projects: the update changes `ci.yml` and adds `code-scanning.yml`. Nothing to do.
