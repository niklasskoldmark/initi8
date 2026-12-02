"""Tests for .github/scripts/release_notes.py."""

import pytest

README = """# Project

## What's new

{start}
{end}

## Next
"""


@pytest.fixture
def repo(release_notes, tmp_path, monkeypatch):
  releases = tmp_path / "docs" / "releases"
  releases.mkdir(parents=True)
  readme = tmp_path / "README.md"
  readme.write_text(README.format(start=release_notes.START, end=release_notes.END), encoding="utf-8")
  monkeypatch.setattr(release_notes, "ROOT", tmp_path)
  monkeypatch.setattr(release_notes, "RELEASES", releases)
  monkeypatch.setattr(release_notes, "UNRELEASED", releases / "unreleased.md")
  monkeypatch.setattr(release_notes, "README", readme)
  return tmp_path


def write(path, text):
  path.write_text(text, encoding="utf-8")


def test_prepare_needs_notes(release_notes, repo):
  write(repo / "docs" / "releases" / "unreleased.md", f"# Unreleased\n\n{release_notes.PLACEHOLDER}\n")
  with pytest.raises(SystemExit, match="Write the release notes"):
    release_notes.prepare("1.0.0", "2026-12-02")


def test_check(release_notes, repo):
  unreleased = repo / "docs" / "releases" / "unreleased.md"
  write(unreleased, f"# Unreleased\n\n{release_notes.PLACEHOLDER}\n")
  with pytest.raises(SystemExit, match="Write the release notes"):
    release_notes.check()
  write(unreleased, "# Unreleased\n\n- A change\n")
  release_notes.check()


def test_prepare(release_notes, repo):
  releases = repo / "docs" / "releases"
  write(releases / "unreleased.md", "# Unreleased\n\n## A topic\n\n- A change. See [X](../../README.md#x).\n")
  release_notes.prepare("1.0.0", "2026-12-02")
  assert (releases / "v1.0.0.md").read_text(encoding="utf-8").startswith("# v1.0.0 — 2026-12-02\n\n## A topic\n")
  assert release_notes.PLACEHOLDER in (releases / "unreleased.md").read_text(encoding="utf-8")
  readme = (repo / "README.md").read_text(encoding="utf-8")
  assert "### v1.0.0 — 2026-12-02\n\n#### A topic" in readme
  assert "See [X](#x)." in readme
  assert "### Unreleased" not in readme


def test_readme_shows_the_newest_releases(release_notes, repo):
  releases = repo / "docs" / "releases"
  for minor in range(8, 12):
    write(releases / f"v0.{minor}.0.md", f"# v0.{minor}.0\n\n- Change {minor}\n")
  readme = release_notes.update_readme((repo / "README.md").read_text(encoding="utf-8"))
  assert readme.index("v0.11.0") < readme.index("v0.10.0") < readme.index("v0.9.0")
  assert "v0.8.0" not in readme


def test_readme_ignores_the_toc_boxes(release_notes, repo):
  write(repo / "docs" / "releases" / "v1.0.0.md", "# v1.0.0\n\n- A change\n")
  once = release_notes.update_readme((repo / "README.md").read_text(encoding="utf-8"))
  box = "<!-- TOC section: generated. Edit the headings, not this list. -->\n- [x](#x)\n<!-- TOC end -->\n\n"
  with_box = once.replace("### v1.0.0\n\n", "### v1.0.0\n\n" + box)
  assert release_notes.update_readme(with_box) == with_box


def test_notes(release_notes, repo, monkeypatch):
  write(repo / "docs" / "releases" / "v1.0.0.md", "# v1.0.0\n\n## Topic\n\n- See [X](../../README.md#x) and [Y](before.md).\n")
  monkeypatch.setattr(release_notes, "commits", lambda _tag: "### Added\n\n- A feature\n")
  notes = release_notes.notes("v1.0.0")
  assert notes.startswith("### Topic\n")
  assert f"[X]({release_notes.REPO_URL}/blob/v1.0.0/README.md#x)" in notes
  assert f"[Y]({release_notes.REPO_URL}/blob/main/docs/releases/before.md)" in notes
  assert "## Every change\n\n#### Added\n\n- A feature" in notes


def test_commits(release_notes, monkeypatch):
  calls = []

  def fake_run(*command: str, check: bool = True) -> str:  # noqa: ARG001  same signature as run()
    calls.append(command)
    if command[:2] == ("git", "describe"):
      return "v0.9.0\n"
    return "## [1.0.0] - 2026-12-02\n\n### Added\n\n- A feature\n"

  monkeypatch.setattr(release_notes, "run", fake_run)
  assert release_notes.commits("v1.0.0") == "### Added\n\n- A feature\n"
  assert calls[-1] == ("git-cliff", "--strip", "header", "v0.9.0..v1.0.0")


def test_commits_of_the_first_tag(release_notes, monkeypatch):
  def fake_run(*command: str, check: bool = True) -> str:  # noqa: ARG001  same signature as run()
    if command[:2] == ("git", "describe"):
      return ""
    if command[:2] == ("git", "rev-list"):
      return "abc123\n"
    assert command[-1] == "abc123..v1.0.0"
    return "### Added\n\n- First\n"

  monkeypatch.setattr(release_notes, "run", fake_run)
  assert "- First" in release_notes.commits("v1.0.0")


def test_main(release_notes, repo, monkeypatch, capsys):
  write(repo / "docs" / "releases" / "v1.0.0.md", "# v1.0.0\n\n- A change\n")
  monkeypatch.setattr("sys.argv", ["release_notes.py", "readme", "--check"])
  assert release_notes.main() == 1
  monkeypatch.setattr("sys.argv", ["release_notes.py", "readme"])
  assert release_notes.main() == 0
  monkeypatch.setattr("sys.argv", ["release_notes.py", "readme", "--check"])
  assert release_notes.main() == 0
  monkeypatch.setattr(release_notes, "commits", lambda _tag: "")
  monkeypatch.setattr("sys.argv", ["release_notes.py", "notes", "v1.0.0"])
  assert release_notes.main() == 0
  assert "- A change" in capsys.readouterr().out
  write(repo / "docs" / "releases" / "unreleased.md", "# Unreleased\n\n- Next\n")
  monkeypatch.setattr("sys.argv", ["release_notes.py", "prepare", "1.1.0", "--date", "2026-12-03"])
  assert release_notes.main() == 0
  assert (repo / "docs" / "releases" / "v1.1.0.md").exists()
