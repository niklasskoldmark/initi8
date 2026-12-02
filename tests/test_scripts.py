"""Tests for the shell scripts that have logic of their own."""

import json
from pathlib import Path
import re
import subprocess
import threading
import urllib.error
import urllib.request

from conftest import ROOT, load
import pytest

blocks = load("{{cookiecutter.project_slug}}/.github/scripts/template_blocks.py", "template_blocks")
sync_files = load("{{cookiecutter.project_slug}}/.github/scripts/sync_files.py", "sync_files")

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


def test_setup_turns_on_auto_merge_with_the_ruleset(tmp_path, monkeypatch):
  monkeypatch.chdir(tmp_path)
  rulesets = tmp_path / ".github" / "rulesets"
  rulesets.mkdir(parents=True)
  (rulesets / "ci-passed.json").write_text('{"name": "CI passed"}', encoding="utf-8")
  (rulesets / "other.json").write_text('{"name": "Other"}', encoding="utf-8")
  gh, calls = fake_gh(
    {("api", "repos/me/tool/rulesets"): (True, "Other\n"), ("api", "repos/me/tool", "--jq", ".visibility"): (True, "public\n")}
  )
  done, report = setup.check(gh, "me/tool", setup.steps(step("auto-merge")), apply=True)
  assert ["api", "-X", "PATCH", "repos/me/tool", "-F", "allow_auto_merge=true"] in calls
  # Only the missing ruleset is created. One GitHub has is left as it is there.
  assert [call for call in calls if "POST" in call] == [
    ["api", "-X", "POST", "repos/me/tool/rulesets", "--input", ".github/rulesets/ci-passed.json"]
  ]
  assert done == set()
  assert report == ["FALSE   Title of auto-merge"]


def test_setup_counts_auto_merge_as_done_with_the_ruleset(tmp_path, monkeypatch):
  monkeypatch.chdir(tmp_path)
  (tmp_path / ".github" / "rulesets").mkdir(parents=True)
  (tmp_path / ".github" / "rulesets" / "ci-passed.json").write_text('{"name": "CI passed"}', encoding="utf-8")
  gh, _calls = fake_gh(
    {("api", "repos/me/tool/rulesets"): (True, "CI passed\n"), ("api", "repos/me/tool", "--jq", ".allow_auto_merge"): (True, "true\n")}
  )
  done, _report = setup.check(gh, "me/tool", setup.steps(step("auto-merge")), apply=False)
  assert done == {"auto-merge"}


def test_new_project_ruleset_requires_the_ci_job(generate):
  project = generate()
  ruleset = json.loads((project / ".github" / "rulesets" / "ci-passed.json").read_text(encoding="utf-8"))
  check = ruleset["rules"][0]["parameters"]["required_status_checks"][0]["context"]
  ci = (project / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
  assert f"    name: {check}\n" in ci
  # The final job needs every other job, or a failed one could slip past the ruleset.
  jobs = re.findall(r"^  ([\w-]+):$", ci.split("\njobs:\n")[1], re.MULTILINE)
  needs = ci.split("  ci-passed:")[1].split("needs: [")[1].split("]")[0].split(", ")
  assert sorted(needs) == sorted(job for job in jobs if job != "ci-passed")


def test_auto_merge_only_for_dependabot_and_template_updates(generate):
  workflow = (generate() / ".github" / "workflows" / "auto-merge.yml").read_text(encoding="utf-8")
  assert "pull_request_target" not in workflow.split("\non:")[1]
  assert "github.event.pull_request.user.login == 'dependabot[bot]'" in workflow
  assert "head.repo.full_name == github.repository" in workflow
  assert "gh pr merge --auto --squash" in workflow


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


app = load("{{cookiecutter.project_slug}}/.github/scripts/github_app.py", "github_app")


def test_github_app_asks_only_for_what_template_updates_need():
  described = app.manifest("me-template-updates", "me/tool", "http://127.0.0.1:5000/done")
  assert described["default_permissions"] == {"contents": "write", "pull_requests": "write", "workflows": "write", "issues": "write"}
  assert described["hook_attributes"]["active"] is False
  assert described["public"] is False
  assert described["redirect_url"] == "http://127.0.0.1:5000/done"


def test_github_app_waits_for_the_code_with_the_right_state():
  # Straight to 127.0.0.1, past any proxy in the environment.
  direct = urllib.request.build_opener(urllib.request.ProxyHandler({}))

  def browser(url) -> None:
    def visit() -> None:
      page = direct.open(url, timeout=10).read().decode()
      found = re.search(r"state=([\w-]+)", page)
      assert found
      state = found.group(1)
      assert "&quot;workflows&quot;" in page
      with pytest.raises(urllib.error.HTTPError, match="400"):
        direct.open(f"{url}done?state=forged&code=wrong", timeout=10)
      direct.open(f"{url}done?state={state}&code=right", timeout=10).read()

    threading.Thread(target=visit).start()

  assert app.wait_for_code("me/tool", "me-template-updates", None, open_page=browser) == "right"


def test_github_app_keeps_the_key_readable_only_by_you(tmp_path):
  folder = tmp_path / "github-app"
  app.save({"slug": "me-updates", "client_id": "Iv1.abc", "id": 7, "pem": "not a real key"}, folder)
  assert (folder / "me-updates.pem").stat().st_mode & 0o777 == 0o600
  assert folder.stat().st_mode & 0o777 == 0o700
  assert "not a real key" not in (folder / "app.json").read_text(encoding="utf-8")
  assert app.load(folder)["client_id"] == "Iv1.abc"


def test_github_app_sends_the_key_through_input_not_the_command_line(tmp_path):
  key = tmp_path / "me-updates.pem"
  key.write_text("not a real key", encoding="utf-8")
  calls = []

  def gh(arguments, given) -> tuple[bool, str]:
    calls.append((arguments, given))
    return True, ""

  assert app.connect(gh, {"client_id": "Iv1.abc", "key": str(key)})
  assert (["variable", "set", "TEMPLATE_UPDATE_APP_CLIENT_ID", "--body", "Iv1.abc"], None) in calls
  assert (["secret", "set", "TEMPLATE_UPDATE_APP_KEY"], "not a real key") in calls
  assert not any("not a real key" in argument for arguments, _given in calls for argument in arguments)


def test_github_app_reuses_the_app_made_before(tmp_path, monkeypatch):
  monkeypatch.setattr(app, "FOLDER", tmp_path)
  app.save({"slug": "me-updates", "client_id": "Iv1.abc", "id": 7, "pem": "not a real key"})
  opened = []
  monkeypatch.setattr(app.webbrowser, "open", opened.append)
  monkeypatch.setattr(app, "wait_for_code", lambda *_arguments: pytest.fail("made a new App"))

  def gh(arguments, _given) -> tuple[bool, str]:
    return True, "me/tool\n" if arguments[0] == "repo" else ""

  assert app.main([], gh) == 0
  assert opened == ["https://github.com/apps/me-updates/installations/new"]


def fake_contents(files):
  # A fake gh for the contents API, from a dict of repo paths to bytes. A folder is any prefix of a path.
  calls = []

  def gh(arguments) -> tuple[bool, bytes]:
    calls.append(arguments)
    raw = "Accept: application/vnd.github.raw" in arguments
    path = arguments[-1].split("/contents/")[1].split("?")[0]
    if path in files:
      return True, files[path] if raw else json.dumps({"type": "file", "path": path}).encode()
    inside = sorted({name[len(path) + 1 :].split("/")[0] for name in files if name.startswith(path + "/")})
    if not inside:
      return False, b""
    listing = [{"path": f"{path}/{name}", "type": "file" if f"{path}/{name}" in files else "dir"} for name in inside]
    return True, json.dumps(listing).encode()

  return gh, calls


def test_sync_list_is_empty_in_a_new_project(generate):
  text = (generate() / ".github" / "sync-files.toml").read_text(encoding="utf-8")
  assert sync_files.entries(text) == []
  # Paths in the list hold other repos' names and media IDs. cspell would flag them in every project with a real list.
  assert text.startswith("# cspell:disable")


@pytest.mark.parametrize("target", ["../outside.json", "/etc/passwd", ".git/hooks/pre-commit"])
def test_sync_refuses_targets_outside_the_project(target):
  with pytest.raises(ValueError, match="inside the project"):
    sync_files.entries(f'[[file]]\nrepo = "me/data"\npath = "a.json"\nto = "{target}"')


def test_sync_copies_a_folder_and_writes_only_what_changed(tmp_path):
  gh, calls = fake_contents({"cases/a.json": b"new", "cases/deep/b.json": b"same", "other.txt": b"x"})
  (tmp_path / "tests" / "data" / "deep").mkdir(parents=True)
  (tmp_path / "tests" / "data" / "deep" / "b.json").write_bytes(b"same")
  todo = sync_files.entries('[[file]]\nrepo = "me/data"\npath = "cases"\nto = "tests/data"\nref = "v2"')
  assert sync_files.sync(gh, todo, tmp_path) == ["tests/data/a.json"]
  assert (tmp_path / "tests" / "data" / "a.json").read_bytes() == b"new"
  assert all(call[-1].endswith("?ref=v2") for call in calls)


def test_sync_stops_on_a_source_it_cannot_read(tmp_path, monkeypatch, capsys):
  monkeypatch.chdir(tmp_path)
  (tmp_path / ".github").mkdir()
  (tmp_path / ".github" / "sync-files.toml").write_text('[[file]]\nrepo = "me/private"\npath = "x.json"', encoding="utf-8")
  gh, _calls = fake_contents({})
  assert sync_files.main(gh) == 1
  assert "Can't read x.json in me/private" in capsys.readouterr().err


def test_file_sync_workflow_reads_sources_with_a_read_only_token(generate):
  workflow = (generate() / ".github" / "workflows" / "file-sync.yml").read_text(encoding="utf-8")
  sources = workflow.split("name: App token for the sources")[1].split("\n\n")[0]
  assert "permission-contents: read" in sources
  assert "write" not in sources
  assert "pull_request" not in workflow
