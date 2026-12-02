"""Tests for the shell scripts that have logic of their own."""

import json
from pathlib import Path
import subprocess

from conftest import ROOT, load

blocks = load("{{cookiecutter.project_slug}}/.github/scripts/template_blocks.py", "template_blocks")

TEMPLATE_UPDATE = ROOT / "{{cookiecutter.project_slug}}" / "scripts" / "template-update.sh"


def run(command, cwd):
  return subprocess.run(["bash", "-c", command], cwd=cwd, capture_output=True, text=True, check=True).stdout  # noqa: S603, S607 - fixed commands in a temporary repo


def conflicts(repo):
  function = TEMPLATE_UPDATE.read_text(encoding="utf-8").split("conflicts() {")[1].split("\n}\n")[0]
  return run(f"conflicts() {{{function}\n}}\nconflicts", repo).split()


def merge_with_a_conflict(repo: Path):
  for command in [
    "git init -q -b main",
    "git config user.email test@example.invalid",
    "git config user.name test",
    "echo start > README.md && git add . && git commit -qm start",
    "git switch -qc other && echo theirs > README.md && git commit -qam theirs",
    "git switch -q main && echo ours > README.md && git commit -qam ours",
    "git merge -q other || true",
  ]:
    run(command, repo)


def test_template_update_lists_a_file_with_conflict_markers(tmp_path):
  merge_with_a_conflict(tmp_path)
  assert conflicts(tmp_path) == ["README.md"]


def test_template_update_accepts_a_fixed_file_before_it_is_added(tmp_path):
  merge_with_a_conflict(tmp_path)
  (tmp_path / "README.md").write_text("fixed\n", encoding="utf-8")
  assert conflicts(tmp_path) == []


def test_template_update_lists_rej_files(tmp_path):
  merge_with_a_conflict(tmp_path)
  (tmp_path / "README.md").write_text("fixed\n", encoding="utf-8")
  (tmp_path / "pyproject.toml.rej").write_text("a hunk\n", encoding="utf-8")
  assert conflicts(tmp_path) == ["pyproject.toml.rej"]


def test_template_update_asks_for_the_option_to_enable(tmp_path):
  run("git init -q -b main", tmp_path)
  (tmp_path / "scripts").mkdir()
  for name in ["template-update.sh", "steps.sh"]:
    (tmp_path / "scripts" / name).write_text((TEMPLATE_UPDATE.parent / name).read_text(encoding="utf-8"), encoding="utf-8")
  result = subprocess.run(["bash", "scripts/template-update.sh", "--enable"], cwd=tmp_path, capture_output=True, text=True, check=False)  # noqa: S607 - the script under test
  assert result.returncode == 2
  assert "--enable <option>" in result.stderr


def block(name, body):
  return f"<!-- initi8:begin {name} -->\n{body}<!-- initi8:end {name} -->\n"


def test_template_blocks_replace_only_the_marked_text():
  project = "# Mine\n\nmy intro\n\n" + block("style", "old\n") + "\nmy notes\n"
  text, added, removed = blocks.sync(project, "# Theirs\n\n" + block("style", "new\n"))
  assert text == "# Mine\n\nmy intro\n\n" + block("style", "new\n") + "\nmy notes\n"
  assert (added, removed) == ([], [])


def test_template_blocks_add_a_new_block_after_the_one_before_it():
  project = block("first", "1\n") + "\nmine\n\n" + block("third", "3\n")
  template = block("first", "1\n") + block("second", "2\n") + block("third", "3\n")
  text, added, _removed = blocks.sync(project, template)
  assert text.index("2\n") < text.index("mine")
  assert added == ["second"]


def test_template_blocks_keep_and_report_a_block_the_template_dropped():
  text, _added, removed = blocks.sync(block("old", "kept\n"), "")
  assert "kept" in text
  assert removed == ["old"]


def test_template_blocks_leave_an_owned_block_alone():
  project = "<!-- initi8:own style -->\nmy own style\n"
  text, added, _removed = blocks.sync(project, block("style", "theirs\n"))
  assert text == project
  assert added == []


def test_template_blocks_change_nothing_the_second_time():
  project = "intro\n\n" + block("a", "old\n")
  template = block("a", "new\n") + block("b", "added\n")
  once, _added, _removed = blocks.sync(project, template)
  assert blocks.sync(once, template)[0] == once


setup = load("{{cookiecutter.project_slug}}/.github/scripts/setup_checklist.py", "setup_checklist")


# Stands in for gh. Answers from a table of argument prefixes, and records every call in the list it returns.
def fake_gh(answers):
  calls = []

  def gh(arguments) -> tuple[bool, str]:
    calls.append(arguments)
    for prefix, answer in answers.items():
      if tuple(arguments[: len(prefix)]) == prefix:
        return answer
    return False, ""

  return gh, calls


def step(step_id, *, done=False):
  return f"- [{'x' if done else ' '}] **Title of {step_id}** (setup:{step_id}): how to do it."


def test_setup_ticks_only_the_steps_that_are_done():
  text = "\n".join([step("a"), step("b"), "Some other line."])
  assert setup.tick(text, {"b"}) == "\n".join([step("a"), step("b", done=True), "Some other line."])


def test_setup_applies_and_checks_the_steps_gh_can_do():
  gh, calls = fake_gh({("api", "repos/me/tool/vulnerability-alerts"): (True, "")})
  todo = setup.steps("\n".join([step("dependabot-alerts"), step("pypi"), step("integration-secrets")]))
  done, report = setup.check(gh, "me/tool", todo, apply=True)
  assert ["api", "-X", "PUT", "repos/me/tool/vulnerability-alerts"] in calls
  assert ["api", "-X", "PUT", "repos/me/tool/environments/pypi"] in calls
  assert done == {"dependabot-alerts"}
  assert report[0].startswith("TRUE")
  assert report[2].startswith("MANUAL")


def test_setup_counts_vulnerability_reporting_as_done_in_a_private_repo():
  gh, calls = fake_gh({("api", "repos/me/tool", "--jq", ".visibility"): (True, "private\n")})
  done, _report = setup.check(gh, "me/tool", setup.steps(step("vulnerability-reporting")), apply=True)
  assert done == {"vulnerability-reporting"}
  assert not any("-X" in call for call in calls)


def test_setup_check_changes_nothing_on_github():
  gh, calls = fake_gh({})
  setup.check(gh, "me/tool", setup.steps(step("dependabot-alerts")), apply=False)
  assert not any("-X" in call for call in calls)


def test_setup_opens_an_issue_once_and_closes_it_when_ticked():
  issues = [
    {"number": 1, "state": "CLOSED", "body": "<!-- setup:skipped -->"},
    {"number": 2, "state": "OPEN", "body": "<!-- setup:finished -->"},
  ]
  gh, calls = fake_gh({("issue", "list"): (True, json.dumps(issues))})
  todo = setup.steps("\n".join([step("new"), step("skipped"), step("finished", done=True)]))
  setup.sync_issues(gh, todo)
  created = [call for call in calls if call[:2] == ["issue", "create"]]
  assert len(created) == 1
  assert "<!-- setup:new -->" in created[0][-1]
  assert ["issue", "close", "2", "--comment", "Done: ticked in SETUP.md."] in calls


def test_setup_checklist_follows_the_options(generate):
  everything = generate(project_slug="everything", use_mkdocs="true", use_integration_tests="true")
  everything = (everything / "SETUP.md").read_text(encoding="utf-8")
  ids = [found.id for found in setup.steps(everything)]
  assert len(ids) == len(set(ids))
  assert set(setup.CHECKS) | set(setup.ACTIONS) <= set(ids)
  internal = (generate(project_slug="internal", license="Proprietary") / "SETUP.md").read_text(encoding="utf-8")
  assert {"pypi", "pages", "integration-secrets"}.isdisjoint(found.id for found in setup.steps(internal))


def test_setup_turns_on_codeql():
  gh, calls = fake_gh({("api", "repos/me/tool/code-scanning/default-setup", "--jq", ".state"): (True, "configured\n")})
  done, _report = setup.check(gh, "me/tool", setup.steps(step("codeql")), apply=True)
  assert ["api", "-X", "PATCH", "repos/me/tool/code-scanning/default-setup", "-f", "state=configured"] in calls
  assert done == {"codeql"}


def test_setup_says_not_available_for_a_paid_step_on_a_private_repo():
  gh, _calls = fake_gh({("api", "repos/me/tool", "--jq", ".visibility"): (True, "private\n")})
  done, report = setup.check(gh, "me/tool", setup.steps(step("push-protection")), apply=True)
  assert done == set()
  assert report[0].startswith("NOT AVAILABLE")


def test_setup_says_false_for_a_paid_step_on_a_public_repo():
  gh, _calls = fake_gh({("api", "repos/me/tool", "--jq", ".visibility"): (True, "public\n")})
  _done, report = setup.check(gh, "me/tool", setup.steps(step("codeql")), apply=False)
  assert report[0].startswith("FALSE")
