---
name: Bug report
about: Something isn't working as expected
title: '[BUG] '
labels: bug
assignees: ''
---

## Environment

- OS: <!-- e.g. macOS 15.2, Ubuntu 24.04, Windows 11 -->
- Python version: <!-- e.g. 3.12.3 -->
- {{ cookiecutter.project_slug }} version: <!-- e.g. 0.2.0 — run: python -c "import {{ cookiecutter.project_slug }}; print({{ cookiecutter.project_slug }}.__version__)" -->

## Steps to reproduce

```python
# minimal example that reproduces the issue
from {{ cookiecutter.project_slug }} import {{ cookiecutter.project_slug }}

{{ cookiecutter.project_slug }}(...)
```

## Expected result

<!-- what you expected to happen -->

## Actual result

<!-- what actually happened — include the full error message and traceback if applicable -->

## Additional context

<!-- anything else that might be relevant -->