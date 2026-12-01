"""Post-generation hook — cleans up optional features."""

import shutil
from pathlib import Path

ROOT = Path.cwd()

# ------------------------------------------------------------------------------
# mkdocs — remove docs files if not enabled
# ------------------------------------------------------------------------------
if "{{cookiecutter.use_mkdocs}}" != "true":  # noqa: PLR0133  rendered by cookiecutter
  paths_to_remove = [
    ROOT / "mkdocs.yml",
    ROOT / "docs",
    ROOT / ".github" / "workflows" / "docs.yml",
  ]
  for path in paths_to_remove:
    if path.is_dir():
      shutil.rmtree(path)
    elif path.is_file():
      path.unlink()

# ------------------------------------------------------------------------------
# .ruff.toml — only there so ruff skips the unrendered template in the initi8 repo.
# In a generated project it would exclude every file and override [tool.ruff].
# ------------------------------------------------------------------------------
(ROOT / ".ruff.toml").unlink(missing_ok=True)
