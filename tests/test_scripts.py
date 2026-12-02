"""Tests for the shell scripts that have logic of their own."""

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
