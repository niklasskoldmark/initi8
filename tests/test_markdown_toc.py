"""Tests for .github/scripts/markdown_toc.py."""

from collections import Counter
import subprocess
import sys

import pytest

LEVELS = range(2, 4)

DOC = """# Title

[TOC]

## One

```
## Not a heading
```

### Sub

#### Too deep

## Two
"""


@pytest.mark.parametrize(
  ("texts", "expected"),
  [
    (["Foo", "Foo", "Foo"], ["foo", "foo-1", "foo-2"]),
    (["What's new"], ["whats-new"]),
    (["2026-12-02 — fixes"], ["2026-12-02--fixes"]),
    (["`code` here"], ["code-here"]),
    (["[Link](https://example.com) text"], ["link-text"]),
  ],
)
def test_anchor(toc, texts, expected):
  seen = Counter()
  assert [toc.anchor(text, seen) for text in texts] == expected


def test_expands_toc(toc):
  result = toc.update(DOC, LEVELS)
  assert "- [One](#one)\n  - [Sub](#sub)\n- [Two](#two)" in result
  assert "Not a heading" not in result.split("<!-- TOC end -->")[0]
  assert "Too deep" not in result.split("<!-- TOC end -->")[0]


def test_gitlab_marker(toc):
  result = toc.update(DOC.replace("[TOC]", "[[_TOC_]]"), LEVELS)
  assert "generated from [[_TOC_]]" in result


def test_second_run_changes_nothing(toc):
  once = toc.update(DOC, LEVELS, details=True, sections=True)
  assert toc.update(once, LEVELS, details=True, sections=True) == once


def test_restore_gives_back_the_tag(toc):
  once = toc.update(DOC, LEVELS, details=True, sections=True)
  assert toc.update(once, LEVELS, restore=True) == DOC


def test_heading_change_updates_the_list(toc):
  once = toc.update(DOC, LEVELS)
  assert "- [Three](#three)" in toc.update(once.replace("## Two", "## Three"), LEVELS)


def test_details_box(toc):
  result = toc.update(DOC, LEVELS, details=True)
  assert '<details name="toc">\n<summary>Contents</summary>\n\n- [One](#one)' in result


def test_sections_box_under_every_heading(toc):
  result = toc.update(DOC, LEVELS, details=True, sections=True)
  assert result.count("<!-- TOC section: generated.") == 3
  assert "- **One**" in result
  assert "  - **Sub**" in result
  assert "- **Two**" in result


def test_no_sections_without_a_tag(toc):
  text = "# Title\n\n## One\n\n## Two\n"
  assert toc.update(text, LEVELS, sections=True) == text


def test_tag_at_the_end_of_a_heading(toc):
  result = toc.update("# Title\n\n## Contents [TOC]\n\n## Usage\n", LEVELS)
  assert result.startswith("# Title\n\n## Contents\n")
  assert "- [Usage](#usage)" in result
  assert "- [Contents](#contents)" not in result


def test_tag_in_a_code_block_stays(toc):
  text = "# Title\n\n```\n[TOC]\n```\n\n## One\n"
  assert toc.update(text, LEVELS) == text


def test_on_github_in_actions(toc, monkeypatch):
  monkeypatch.setenv("GITHUB_ACTIONS", "true")
  assert toc.on_github()


@pytest.mark.parametrize(("url", "expected"), [("git@github.com:me/repo.git", True), ("https://gitlab.com/me/repo.git", False)])
def test_on_github_from_the_remote(toc, monkeypatch, url, expected):
  monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
  monkeypatch.setattr(subprocess, "run", lambda *_args, **_kwargs: subprocess.CompletedProcess([], 0, stdout=url + "\n"))
  assert toc.on_github() is expected


def test_main_check_changes_nothing(toc, tmp_path, monkeypatch):
  path = tmp_path / "README.md"
  path.write_text(DOC, encoding="utf-8")
  monkeypatch.setattr(sys, "argv", ["markdown_toc.py", "--check", str(path)])
  assert toc.main() == 1
  assert path.read_text(encoding="utf-8") == DOC


def test_main_writes(toc, tmp_path, monkeypatch):
  path = tmp_path / "README.md"
  path.write_text(DOC, encoding="utf-8")
  monkeypatch.setattr(sys, "argv", ["markdown_toc.py", str(path)])
  assert toc.main() == 0
  assert "<!-- TOC end -->" in path.read_text(encoding="utf-8")
  monkeypatch.setattr(sys, "argv", ["markdown_toc.py", "--check", str(path)])
  assert toc.main() == 0


def test_main_if_github_skips_elsewhere(toc, tmp_path, monkeypatch):
  path = tmp_path / "README.md"
  path.write_text(DOC, encoding="utf-8")
  monkeypatch.setattr(toc, "on_github", lambda: False)
  monkeypatch.setattr(sys, "argv", ["markdown_toc.py", "--if-github", str(path)])
  assert toc.main() == 0
  assert path.read_text(encoding="utf-8") == DOC
