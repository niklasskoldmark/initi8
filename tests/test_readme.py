"""Tests for initi8's own README: tables of contents, links to headings and links to files."""

import re
from urllib.parse import unquote

from conftest import ROOT
import pytest

README = (ROOT / "README.md").read_text(encoding="utf-8")
LEVELS = range(2, 4)
LINK = re.compile(r"\]\(([^)\s]+)\)")


@pytest.fixture(scope="module")
def anchors(toc):
  return {slug for _number, _level, _text, slug in toc.headings(README.split("\n"))}


def test_tables_of_contents_up_to_date(toc):
  assert toc.update(README, LEVELS, details=True, sections=True) == README, "Run markdown_toc.py --details --sections README.md"


def test_links_to_headings(anchors):
  broken = {link for link in LINK.findall(README) if link.startswith("#") and link[1:] not in anchors}
  assert not broken


def test_whats_new_up_to_date(release_notes):
  assert release_notes.update_readme(README) == README, "Run release_notes.py readme"


def test_links_in_release_files():
  for path in (ROOT / "docs" / "releases").glob("*.md"):
    for link in LINK.findall(path.read_text(encoding="utf-8")):
      target = link.split("#")[0]
      if target and not link.startswith(("http://", "https://")):
        assert (path.parent / target).exists(), f"{path.name}: {link}"


@pytest.mark.parametrize("name", ["README.md", "ARCHITECTURE.md", "ROADMAP.md", "AGENTS.md"])
def test_links_between_the_docs(toc, name):
  """Every link to a heading, in the same file or another one, has that heading."""
  text = (ROOT / name).read_text(encoding="utf-8")
  for link in LINK.findall(text):
    if link.startswith(("http://", "https://", "mailto:")):
      continue
    target, _, anchor = link.partition("#")
    path = ROOT / unquote(target or name)
    assert path.exists(), f"{name}: {link}"
    if anchor and path.suffix == ".md":
      slugs = {slug for _number, _level, _text, slug in toc.headings(path.read_text(encoding="utf-8").split("\n"))}
      assert anchor in slugs, f"{name}: {link}"


def test_links_to_files():
  local = {link.split("#")[0] for link in LINK.findall(README) if not link.startswith(("#", "http://", "https://", "mailto:"))}
  missing = {link for link in local if not (ROOT / unquote(link)).exists()}
  assert not missing


def working_style(path):
  text = path.read_text(encoding="utf-8")
  start = text.index("## Working style")
  section = text[start : text.index("\n## ", start + 1)]
  return "\n".join(line for line in section.splitlines() if not line.startswith("<!-- initi8:")).strip()


def test_agents_files_share_the_working_style():
  assert working_style(ROOT / "AGENTS.md") == working_style(ROOT / "{{cookiecutter.project_slug}}" / "AGENTS.md")


def test_roadmap_ids_are_unique_and_rows_sorted():
  rows = [line.split(" | ") for line in (ROOT / "ROADMAP.md").read_text(encoding="utf-8").splitlines() if re.match(r"\| R\d+ \|", line)]
  ids = [row[0].removeprefix("| ") for row in rows]
  assert len(ids) == len(set(ids)), "an ID is used twice"
  order = [(int(row[1]), int(row[2])) for row in rows]
  assert order == sorted(order), "sort the ideas by priority, then effort"
