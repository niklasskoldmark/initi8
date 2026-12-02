"""Post-generation hook — cleans up optional features."""

import json
from pathlib import Path
import shutil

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
# Integration tests — remove the folder and workflow if not enabled
# ------------------------------------------------------------------------------
if "{{cookiecutter.use_integration_tests}}" != "true":  # noqa: PLR0133  rendered by cookiecutter
  shutil.rmtree(ROOT / "tests" / "integration")
  (ROOT / ".github" / "workflows" / "integration.yml").unlink()

# ------------------------------------------------------------------------------
# .ruff.toml — only there so ruff skips the unrendered template in the initi8 repo.
# In a generated project it would exclude every file and override [tool.ruff].
# ------------------------------------------------------------------------------
(ROOT / ".ruff.toml").unlink(missing_ok=True)

# ------------------------------------------------------------------------------
# Swedish — dictionary extension and Swedish quotes for projects with Swedish text.
# Done here so the template's JSON files stay valid JSON without Jinja in them.
# ------------------------------------------------------------------------------
LANGUAGES = "{{cookiecutter.spell_languages}}".split(",")  # noqa: SIM905  rendered by cookiecutter
if "sv" in LANGUAGES:
  extensions_path = ROOT / ".vscode" / "extensions.json"
  extensions = json.loads(extensions_path.read_text(encoding="utf-8"))
  extensions["recommendations"].append("streetsidesoftware.code-spell-checker-swedish")
  extensions_path.write_text(json.dumps(extensions, indent=2) + "\n", encoding="utf-8")

  # Swedish texts copied from authorities use typographic quotes and dashes.
  # VS Code flags them as look-alike characters unless they are allowed here.
  settings_path = ROOT / ".vscode" / "settings.json"
  settings = json.loads(settings_path.read_text(encoding="utf-8"))
  settings["editor.unicodeHighlight.allowedCharacters"] = dict.fromkeys("\u2018\u2019\u201c\u201d\u2013", True)
  settings_path.write_text(json.dumps(settings, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# ------------------------------------------------------------------------------
# Copilot commit messages — instructions for the sparkle button in Source Control.
# Conventional Commits, so git-cliff can sort them into the changelog.
# ------------------------------------------------------------------------------
if "{{cookiecutter.copilot_commit_messages}}" == "true":  # noqa: PLR0133  rendered by cookiecutter
  settings_path = ROOT / ".vscode" / "settings.json"
  settings = json.loads(settings_path.read_text(encoding="utf-8"))
  settings["github.copilot.chat.commitMessageGeneration.instructions"] = [
    {"text": "Use Conventional Commits: feat, fix, docs, refactor, perf, test, ci or chore, then a colon and a short summary."},
    {"text": "Write the summary in lowercase imperative, max 72 characters."},
    {"text": "After a blank line, list the changes as short bullets. One idea per bullet. Say why, not only what."},
    {"text": "Never add Co-Authored-By or other trailers."},
  ]
  settings_path.write_text(json.dumps(settings, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

  extensions_path = ROOT / ".vscode" / "extensions.json"
  extensions = json.loads(extensions_path.read_text(encoding="utf-8"))
  extensions["recommendations"].append("github.copilot-chat")
  extensions_path.write_text(json.dumps(extensions, indent=2) + "\n", encoding="utf-8")

# ------------------------------------------------------------------------------
# Markdown TOC — the script, its workflow and its pre-commit hook only when chosen.
# The hook is cut out here, so the template's .pre-commit-config.yaml stays valid YAML for Dependabot.
# ------------------------------------------------------------------------------
if "{{cookiecutter.markdown_toc}}" != "true":  # noqa: PLR0133  rendered by cookiecutter
  config_path = ROOT / ".pre-commit-config.yaml"
  config = config_path.read_text(encoding="utf-8")
  hook = config[config.index("      - id: markdown-toc\n") :]
  config_path.write_text(config.replace(hook[: hook.index("\n\n") + 2], ""), encoding="utf-8")
  (ROOT / ".github" / "scripts" / "markdown_toc.py").unlink()
  (ROOT / ".github" / "workflows" / "markdown-toc.yml").unlink()
  scripts = ROOT / ".github" / "scripts"
  if not any(scripts.iterdir()):
    scripts.rmdir()

# ------------------------------------------------------------------------------
# License — keep the chosen text as LICENSE, drop the others.
# ------------------------------------------------------------------------------
LICENSES = ROOT / ".licenses"
shutil.copyfile(LICENSES / "{{cookiecutter.license}}.txt", ROOT / "LICENSE")
shutil.rmtree(LICENSES)
