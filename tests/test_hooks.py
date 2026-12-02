"""Tests for the cookiecutter hooks: the answers they reject, and the files they keep, change or remove."""

import json
from pathlib import Path
import subprocess
import tomllib

from cookiecutter.exceptions import FailedHookException
import pytest
from ruff.__main__ import find_ruff_bin

COOKIECUTTER = json.loads((Path(__file__).resolve().parent.parent / "cookiecutter.json").read_text(encoding="utf-8"))
NEWEST = int(COOKIECUTTER["_python_newest"].split(".")[1])

LICENSES = {
  "MIT": "MIT License",
  "Apache-2.0": "Apache License",
  "BSD-3-Clause": "BSD 3-Clause License",
  "MPL-2.0": "Mozilla Public License Version 2.0",
  "GPL-3.0-or-later": "GNU GENERAL PUBLIC LICENSE",
  "EUPL-1.2": "EUROPEAN UNION PUBLIC LICENCE",
  "Proprietary": "All rights reserved.",
}


# Files that are only in a project with the option on. .ruff.toml and licenses/ never reach a project.
OPTIONAL = ["mkdocs.yml", "docs", ".github/workflows/docs.yml", "tests/integration", ".github/workflows/integration.yml"]
OPTIONAL += [".github/scripts/markdown_toc.py", ".github/workflows/markdown-toc.yml"]
OPTIONAL += [".ruff.toml", "licenses", ".devcontainer"]
OPTIONAL += ["src/mypackage/settings.py", "tests/test_settings.py", ".env.example"]
PYTHON_CLASSIFIER = "Programming Language :: Python :: 3."


def pyproject(project):
  return tomllib.loads((project / "pyproject.toml").read_text(encoding="utf-8"))


def vscode(project, name):
  return json.loads((project / ".vscode" / f"{name}.json").read_text(encoding="utf-8"))


# ------------------------------------------------------------------------------
# pre_gen_project.py — bad answers stop before any file is written
# ------------------------------------------------------------------------------
@pytest.mark.parametrize(
  "context",
  [
    {"project_slug": "My_Package"},
    {"project_slug": "my--package"},
    {"project_slug": "-package"},
    {"package_name": "my-package"},
    {"project_slug": "import"},
    {"project_slug": "json"},
    {"project_slug": "test"},
    {"project_slug": "tests"},
    {"class_name": "My.Package"},
    {"class_name": "class"},
    {"python_requires": ">=3.10"},
    {"python_requires": ">=3.99"},
    {"python_requires": "~=3.11"},
    {"python_requires": ">=3.11,<4"},
  ],
)
def test_rejects(generate, tmp_path, context):
  with pytest.raises(FailedHookException):
    generate(**context)
  assert not any(tmp_path.iterdir())


@pytest.mark.parametrize(
  ("slug", "package", "class_name"),
  [("mypackage", "mypackage", "Mypackage"), ("my-package", "my_package", "MyPackage"), ("my.pkg", "my_pkg", "MyPkg")],
)
def test_names(generate, slug, package, class_name):
  project = generate(project_slug=slug)
  assert project.name == slug
  assert pyproject(project)["project"]["name"] == slug
  assert (project / "src" / package / "py.typed").is_file()
  assert f"class {class_name}:" in (project / "src" / package / "core.py").read_text(encoding="utf-8")


def test_nothing_left_unrendered(generate):
  project = generate(use_mkdocs="true", use_integration_tests="true", markdown_toc="true", use_devcontainer="true", use_settings="true")
  for path in project.rglob("*"):
    if path.is_file() and path.name != ".cruft.json":
      assert "cookiecutter." not in path.read_text(encoding="utf-8"), path


# ------------------------------------------------------------------------------
# post_gen_project.py — optional parts
# ------------------------------------------------------------------------------
def test_defaults_remove_the_optional_parts(generate):
  project = generate()
  for gone in OPTIONAL:
    assert not (project / gone).exists(), gone


def test_mkdocs(generate):
  project = generate(use_mkdocs="true")
  assert (project / "mkdocs.yml").is_file()
  assert (project / "docs" / "index.md").is_file()
  assert (project / ".github" / "workflows" / "docs.yml").is_file()


def test_integration_tests(generate):
  project = generate(use_integration_tests="true")
  assert (project / "tests" / "integration" / "test_example.py").is_file()
  assert (project / ".github" / "workflows" / "integration.yml").is_file()


@pytest.mark.parametrize(("languages", "swedish"), [("en", False), ("en,sv", True)])
def test_spell_languages(generate, languages, swedish):
  project = generate(spell_languages=languages)
  assert ("streetsidesoftware.code-spell-checker-swedish" in vscode(project, "extensions")["recommendations"]) is swedish
  assert ("editor.unicodeHighlight.allowedCharacters" in vscode(project, "settings")) is swedish
  assert ("@cspell/dict-sv" in (project / ".github" / "cspell-cli.yaml").read_text(encoding="utf-8")) is swedish
  assert "id: cspell" in (project / ".pre-commit-config.yaml").read_text(encoding="utf-8")


@pytest.mark.parametrize("enabled", [True, False])
def test_copilot_commit_messages(generate, enabled):
  project = generate(copilot_commit_messages=str(enabled).lower())
  assert ("github.copilot.chat.commitMessageGeneration.instructions" in vscode(project, "settings")) is enabled
  assert ("github.copilot-chat" in vscode(project, "extensions")["recommendations"]) is enabled


@pytest.mark.parametrize("enabled", [True, False])
def test_markdown_toc(generate, enabled):
  project = generate(markdown_toc=str(enabled).lower())
  assert (project / ".github" / "scripts" / "markdown_toc.py").is_file() is enabled
  assert (project / ".github" / "workflows" / "markdown-toc.yml").is_file() is enabled
  config = (project / ".pre-commit-config.yaml").read_text(encoding="utf-8")
  assert ("id: markdown-toc" in config) is enabled
  assert "id: pytest" in config
  assert ("[TOC]" in (project / "README.md").read_text(encoding="utf-8")) is enabled


@pytest.mark.parametrize("enabled", [True, False])
def test_devcontainer(generate, enabled):
  project = generate(use_devcontainer=str(enabled).lower(), spell_languages="en,sv")
  dependabot = (project / ".github" / "dependabot.yml").read_text(encoding="utf-8")
  assert ('package-ecosystem: "docker"' in dependabot) is enabled
  assert dependabot.endswith("\n")
  assert not dependabot.endswith("\n\n")
  if enabled:
    config = json.loads((project / ".devcontainer" / "devcontainer.json").read_text(encoding="utf-8"))
    assert config["customizations"]["vscode"]["extensions"] == vscode(project, "extensions")["recommendations"]
    assert "streetsidesoftware.code-spell-checker-swedish" in config["customizations"]["vscode"]["extensions"]
    assert config["mounts"] == ["source=mypackage-venv,target=${containerWorkspaceFolder}/.venv,type=volume"]
    assert (project / ".devcontainer" / "post-create.sh").stat().st_mode & 0o111
    assert "FROM ghcr.io/astral-sh/uv:" in (project / ".devcontainer" / "Dockerfile").read_text(encoding="utf-8")


def test_agents_md(generate):
  project = generate(project_slug="my-tool")
  agents = (project / "AGENTS.md").read_text(encoding="utf-8")
  assert "working on my-tool" in agents
  assert "src/my_tool/" in agents
  assert agents.rstrip().endswith("decisions an assistant should know about.")


def test_architecture_md(generate):
  project = generate(project_slug="my-tool", project_description="Looks things up")
  architecture = (project / "ARCHITECTURE.md").read_text(encoding="utf-8")
  assert "What my-tool is made of" in architecture
  assert "Looks things up" in architecture
  assert "`src/my_tool/core.py`" in architecture
  assert 'ext{{"external services"}}:::service' in architecture
  assert "Read `ARCHITECTURE.md` before you start." in (project / "AGENTS.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("enabled", [True, False])
def test_settings_read_secrets_from_outside_the_project(generate, enabled):
  project = generate(project_slug="my-tool", use_settings=str(enabled).lower())
  assert (project / "src" / "my_tool" / "settings.py").is_file() is enabled
  assert (project / "tests" / "test_settings.py").is_file() is enabled
  assert (project / ".env.example").is_file() is enabled
  dependencies = pyproject(project)["project"]["dependencies"]
  assert ("pydantic-settings>=2.10" in dependencies) is enabled
  assert ("keyring>=25" in dependencies) is enabled
  if enabled:
    settings = (project / "src" / "my_tool" / "settings.py").read_text(encoding="utf-8")
    assert 'env_prefix="MY_TOOL_"' in settings
    assert 'SERVICE = "my-tool"' in settings


def test_env_files_stay_out_of_git(generate):
  ignored = (generate() / ".gitignore").read_text(encoding="utf-8").splitlines()
  assert ".env" in ignored
  assert "!.env.example" in ignored


@pytest.mark.parametrize("settings", [True, False])
def test_contributing_holds_what_the_template_keeps_current(generate, settings):
  project = generate(use_settings=str(settings).lower())
  contributing = (project / "CONTRIBUTING.md").read_text(encoding="utf-8")
  readme = (project / "README.md").read_text(encoding="utf-8")
  assert "| `scripts/template-update.sh` |" in contributing
  assert "## Conventions" in contributing
  assert ("## Configuration" in contributing) is settings
  assert "[CONTRIBUTING.md](CONTRIBUTING.md)" in readme
  assert "## Conventions" not in readme
  assert "scripts/release.sh" not in readme


def test_import_rules_forbid_cycles_in_the_package(generate):
  config = pyproject(generate(project_slug="my-tool"))["tool"]["importlinter"]
  assert config["root_package"] == "my_tool"
  # Type-only imports never run, and models that point at each other need them.
  assert config["exclude_type_checking_imports"] is True
  assert config["contracts"][0]["type"] == "acyclic_siblings"
  assert config["contracts"][0]["ancestors"] == ["my_tool"]


def test_submodules_need_a_dependabot_entry(generate):
  project = generate()
  config = (project / ".pre-commit-config.yaml").read_text(encoding="utf-8")
  entry = config.split("id: dependabot-submodules")[1].split("entry: bash -c '")[1].split("'\n")[0]

  def passes() -> bool:
    return subprocess.run(["bash", "-c", entry], cwd=project, capture_output=True, check=False).returncode == 0  # noqa: S603, S607 - the hook's own command

  assert passes()
  (project / ".gitmodules").write_text('[submodule "x"]\n', encoding="utf-8")
  assert not passes()
  dependabot = project / ".github" / "dependabot.yml"
  turned_on = dependabot.read_text(encoding="utf-8").replace("  # - package-ecosystem", "  - package-ecosystem")
  dependabot.write_text(turned_on, encoding="utf-8")
  assert passes()


def test_template_readme_keeps_the_tag():
  # initi8's own TOC hook and workflow must skip the template folder. A generated list there would end up in every project.
  readme = (Path(__file__).resolve().parent.parent / "{{cookiecutter.project_slug}}" / "README.md").read_text(encoding="utf-8")
  assert "[TOC]" in readme
  assert "TOC start" not in readme
  assert "TOC section" not in readme


def test_new_readme_has_the_standard_sections(generate):
  readme = (generate(license="EUPL-1.2") / "README.md").read_text(encoding="utf-8")
  headings = [line for line in readme.splitlines() if line.startswith("## ")]
  assert headings == [
    "## Features",
    "## Install",
    "## Usage",
    "## Configuration",
    "## Contributing",
    "## Security",
    "## Changelog",
    "## License",
  ]
  assert "actions/workflows/ci.yml/badge.svg" in readme
  # shields.io reads a single dash as the separator, so the dash in a license name is doubled.
  assert "badge/license-EUPL--1.2-blue" in readme


def test_template_update_workflow(generate):
  workflow = (generate() / ".github" / "workflows" / "template-update.yml").read_text(encoding="utf-8")
  # The built-in token only reads. Pushes go through the App or the token, which may change workflow files.
  assert "      contents: read" in workflow
  assert "      contents: write" not in workflow
  assert "permission-workflows: write" in workflow
  assert "secrets.TEMPLATE_UPDATE_TOKEN" in workflow
  assert "gh issue create" in workflow
  # initi8's Release workflow starts it right after a release.
  assert "types: [initi8-release]" in workflow


def test_scripts(generate):
  project = generate()
  for name in [
    "scripts/release.sh",
    "scripts/template-update.sh",
    "scripts/ship.sh",
    "scripts/check.sh",
    "scripts/setup.sh",
    ".github/scripts/wait_for_ci.sh",
  ]:
    assert (project / name).stat().st_mode & 0o111, f"{name} is not executable"
  assert (project / "scripts" / "steps.sh").is_file()


def test_requests_is_banned(generate):
  project = generate()
  (project / "src" / "mypackage" / "fetch.py").write_text('"""Fetch."""\n\nimport requests\n', encoding="utf-8")
  command = [find_ruff_bin(), "check", "--select", "TID251", "--no-cache", "src"]
  result = subprocess.run(command, cwd=project, capture_output=True, text=True, check=False)  # noqa: S603 - ruff from the venv, fixed arguments
  assert result.returncode == 1
  assert "Use httpx" in result.stdout


def test_security_policy(generate):
  project = generate(project_slug="my-package")
  assert "github.com/niklasskoldmark/my-package/security/advisories/new" in (project / "SECURITY.md").read_text(encoding="utf-8")


@pytest.mark.parametrize(("spdx", "title"), LICENSES.items())
def test_license(generate, spdx, title):
  project = generate(license=spdx)
  text = (project / "LICENSE").read_text(encoding="utf-8")
  assert title in text
  assert "{%" not in text
  metadata = pyproject(project)["project"]
  assert metadata["license"] == ("LicenseRef-Proprietary" if spdx == "Proprietary" else spdx)
  assert ("Private :: Do Not Upload" in metadata["classifiers"]) is (spdx == "Proprietary")


# ------------------------------------------------------------------------------
# Python versions follow python_requires
# ------------------------------------------------------------------------------
@pytest.mark.parametrize("oldest", [11, 14])
def test_python_versions(generate, oldest):
  project = generate(python_requires=f">=3.{oldest}")
  versions = [f"3.{minor}" for minor in range(oldest, NEWEST + 1)]
  classifiers = [c.rsplit(" ", 1)[1] for c in pyproject(project)["project"]["classifiers"] if c.startswith(PYTHON_CLASSIFIER)]
  assert classifiers == versions
  ci = (project / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
  assert "python-version: [" + ", ".join(f'"{v}"' for v in versions) + "]" in ci


def test_initi8_release_starts_the_template_updates():
  workflow = (Path(__file__).resolve().parent.parent / ".github" / "workflows" / "release.yml").read_text(encoding="utf-8")
  projects = workflow.split("\n  projects:\n")[1]
  # Only after a real release, and only with the App's credentials.
  assert "github.event_name == 'push' && vars.TEMPLATE_UPDATE_APP_CLIENT_ID != ''" in projects
  assert "event_type=initi8-release" in projects
  # The token can send the event, and nothing more.
  assert [line.strip() for line in projects.splitlines() if "permission-" in line] == [
    "permission-contents: write  # what a repository_dispatch needs, and all this token can do"
  ]


def test_rej_files_fail_ci_and_pre_commit(generate):
  project = generate()
  config = (project / ".pre-commit-config.yaml").read_text(encoding="utf-8")
  hook = config.split("id: no-rej-files")[1].split("\n\n")[0]
  assert "language: fail" in hook
  assert "files: \\.rej$" in hook
  # In the security job, which runs on every change, documentation-only ones too.
  ci = (project / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
  security = ci.split("\n  security:\n")[1].split("\n  package:\n")[0]
  assert 'git ls-files "*.rej"' in security
