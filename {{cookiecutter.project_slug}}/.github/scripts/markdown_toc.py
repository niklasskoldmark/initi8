"""Expand [TOC] and [[_TOC_]] in Markdown files into a table of contents.

GitLab, Bitbucket and others render these tags themselves. GitHub doesn't.
This script replaces a tag on its own line with a list of links to the headings.
A tag at the end of a heading, like "## Usage [TOC]", works too: the list goes right under that heading.
With --sections, every heading also gets a small collapsed box with the main sections, so a reader can jump anywhere from anywhere.
The list sits between two comments. Later runs rewrite only what is between them, so the list never grows.
The start comment remembers the tag, so --restore can turn the list back into it, for example before moving to GitLab.

Usage:
  python .github/scripts/markdown_toc.py README.md docs/index.md
  python .github/scripts/markdown_toc.py --if-github README.md    only on GitHub, for the pre-commit hook
  python .github/scripts/markdown_toc.py --check README.md        exit 1 if a file would change
  python .github/scripts/markdown_toc.py --restore README.md      turn the lists back into the tags
  python .github/scripts/markdown_toc.py --details README.md      the list in a collapsible box
  python .github/scripts/markdown_toc.py --sections README.md     also a small box under every heading
"""

from __future__ import annotations

import argparse
from collections import Counter
import os
from pathlib import Path
import re
import subprocess
import sys

MARKERS = ("[TOC]", "[[_TOC_]]")
END = "<!-- TOC end -->"
SECTION_START = "<!-- TOC section: generated. Edit the headings, not this list. -->"
START_RE = re.compile(r"^<!-- TOC start: generated from (\[TOC\]|\[\[_TOC_\]\])\. .*-->$")
HEADING_RE = re.compile(r"^(#{1,6})[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$")
FENCE_RE = re.compile(r"^[ ]{0,3}(`{3,}|~{3,})")


def start_comment(marker: str) -> str:
  """Build the comment that opens a generated list.

  Args:
    marker: The tag the list was generated from.

  Returns:
    The comment line.

  Examples:
    >>> start_comment("[TOC]")
    '<!-- TOC start: generated from [TOC]. Edit the headings, not this list. -->'
  """
  return f"<!-- TOC start: generated from {marker}. Edit the headings, not this list. -->"


def plain(text: str) -> str:
  """Strip inline Markdown from a heading, the way GitHub shows its text.

  Args:
    text: The heading text.

  Returns:
    The text without links, images, code marks, emphasis or HTML tags.

  Examples:
    >>> plain("The `license` [choice](#license) **now**")
    'The license choice now'
  """
  text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
  text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
  text = re.sub(r"<[^>]+>", "", text)
  text = text.replace("`", "")
  return re.sub(r"(\*\*|__|\*|_(?=\S)|(?<=\S)_|~~)", "", text)


def anchor(text: str, seen: Counter[str]) -> str:
  """Make GitHub's anchor for a heading, numbering repeats like GitHub does.

  Args:
    text: The heading text.
    seen: Anchors made so far in this file. Updated.

  Returns:
    The anchor, without the leading #.

  Examples:
    >>> seen = Counter()
    >>> anchor("What's new", seen)
    'whats-new'
    >>> anchor("2026-12-02 — license choice", seen)
    '2026-12-02--license-choice'
    >>> anchor("Förnamn och efternamn", seen)
    'förnamn-och-efternamn'
    >>> anchor("What's new", seen)
    'whats-new-1'
  """
  slug = re.sub(r"[^\w\- ]", "", plain(text).strip().lower()).replace(" ", "-")
  count = seen[slug]
  seen[slug] += 1
  return slug if count == 0 else f"{slug}-{count}"


def headings(lines: list[str]) -> list[tuple[int, int, str, str]]:
  """Find the headings outside code blocks.

  Args:
    lines: The file's lines.

  Returns:
    Line number, level, text and anchor of each heading, in order.

  Examples:
    >>> headings(["# Title", "## A", "```bash", "# not a heading", "```", "## A"])
    [(0, 1, 'Title', 'title'), (1, 2, 'A', 'a'), (5, 2, 'A', 'a-1')]
  """
  found = []
  seen: Counter[str] = Counter()
  fence = ""
  for number, line in enumerate(lines):
    match = FENCE_RE.match(line)
    if match and (not fence or match.group(1).startswith(fence)):
      fence = "" if fence else match.group(1)[:3]
      continue
    if fence:
      continue
    heading = HEADING_RE.match(line)
    if heading:
      text = heading.group(2)
      found.append((number, len(heading.group(1)), plain(text).strip(), anchor(text, seen)))
  return found


def toc_lines(lines: list[str], levels: range, skip: int = -1) -> list[str]:
  """Build the list of links for the headings at the given levels.

  Args:
    lines: The file's lines.
    levels: Heading levels to include, e.g. range(2, 4) for ## and ###.
    skip: Line number of a heading to leave out: the one the list sits under.

  Returns:
    The list lines, indented by level.

  Examples:
    >>> toc_lines(["# Title", "## Contents", "## Usage", "### Create", "#### Deep"], range(2, 4), skip=1)
    ['- [Usage](#usage)', '  - [Create](#create)']
  """
  found = [(level, text, slug) for number, level, text, slug in headings(lines) if level in levels and number != skip]
  return [f"{'  ' * (level - levels.start)}- [{text}](#{slug})" for level, text, slug in found]


def wrap(items: list[str], *, details: bool) -> list[str]:
  """Put the list in a collapsible box, if asked to.

  GitHub keeps the HTML details element, so readers can open and close the list.
  All boxes share the name "toc". Browsers then keep only one of them open: opening one closes the others.
  The blank lines let GitHub render the Markdown list inside it.

  Args:
    items: The list lines.
    details: Wrap them in a details element.

  Returns:
    The lines to write between the comments.

  Examples:
    >>> wrap(["- [A](#a)"], details=True)
    ['<details name="toc">', '<summary>Contents</summary>', '', '- [A](#a)', '', '</details>']
    >>> wrap(["- [A](#a)"], details=False)
    ['- [A](#a)']
  """
  return ["<details name=\"toc\">", "<summary>Contents</summary>", "", *items, "", "</details>"] if details else items


def split_heading_tags(lines: list[str]) -> list[str]:
  """Move a tag at the end of a heading to a line of its own under the heading.

  Args:
    lines: The file's lines.

  Returns:
    The lines, with "## Usage [TOC]" turned into "## Usage", a blank line and "[TOC]".

  Examples:
    >>> split_heading_tags(["## Usage [TOC]", "text", "### Deep [[_TOC_]]", "## Plain"])
    ['## Usage', '', '[TOC]', '', 'text', '### Deep', '', '[[_TOC_]]', '', '## Plain']
  """
  out: list[str] = []
  fence = ""
  for line in lines:
    match = FENCE_RE.match(line)
    if match and (not fence or match.group(1).startswith(fence)):
      fence = "" if fence else match.group(1)[:3]
    tag = next((marker for marker in MARKERS if line.rstrip().endswith(" " + marker)), None)
    if not fence and tag and HEADING_RE.match(line):
      out += [line.rstrip()[: -len(tag)].rstrip(), "", tag, ""]
    else:
      out.append(line)
  return out


def update(text: str, levels: range, *, restore: bool = False, details: bool = False, sections: bool = False) -> str:
  r"""Expand the tags, refresh the generated lists, or turn the lists back into tags.

  Args:
    text: The Markdown file's content.
    levels: Heading levels to include.
    restore: Turn the generated lists back into the tags they came from.
    details: Put the list in a collapsible box, closed until the reader clicks Contents.
    sections: Also put a small box under every heading, when the file has a full list.

  Returns:
    The new content. The same as the input when nothing changes.

  Examples:
    >>> once = update("# T\n\n[TOC]\n\n## A\n", range(2, 4))
    >>> print(once)
    # T
    <BLANKLINE>
    <!-- TOC start: generated from [TOC]. Edit the headings, not this list. -->
    - [A](#a)
    <!-- TOC end -->
    <BLANKLINE>
    ## A
    <BLANKLINE>
    >>> update(once, range(2, 4)) == once
    True
    >>> update(once, range(2, 4), restore=True)
    '# T\n\n[TOC]\n\n## A\n'
  """
  lines = without_sections(split_heading_tags(text.split("\n")))
  out: list[str] = []
  fence = ""
  index = 0
  section = -1
  while index < len(lines):
    line = lines[index]
    match = FENCE_RE.match(line)
    if match and (not fence or match.group(1).startswith(fence)):
      fence = "" if fence else match.group(1)[:3]
    if not fence and HEADING_RE.match(line):
      section = index
    start = None if fence else START_RE.match(line.strip())
    if start and END in lines[index:]:
      marker = start.group(1)
      index = lines.index(END, index) + 1
      out += [marker] if restore else [start_comment(marker), *wrap(toc_lines(lines, levels, section), details=details), END]
      continue
    if not fence and not restore and line.strip() in MARKERS:
      out += [start_comment(line.strip()), *wrap(toc_lines(lines, levels, section), details=details), END]
    else:
      out.append(line)
    index += 1
  if sections and not restore and any(START_RE.match(line.strip()) for line in out):
    out = with_sections(out, levels)
  return "\n".join(out)


def section_box(found: list[tuple[int, int, str, str]], current: int, levels: range) -> list[str]:
  """Build the small box for one heading: the main sections, and the subsections of the current one.

  Args:
    found: All headings, from headings().
    current: Index in found of the heading the box goes under.
    levels: Heading levels to include.

  Returns:
    The box's lines, markers included. The current heading is bold and not a link.

  Examples:
    >>> found = headings(["# T", "## A", "### A1", "## B", "### B1"])
    >>> section_box(found, 2, range(2, 4))[4:-3]
    ['- [A](#a)', '  - **A1**', '- [B](#b)']
  """
  top, rest = levels.start, levels.stop - 1
  parent = next(i for i in range(current, -1, -1) if found[i][1] <= top)
  lines = []
  for index, (_, level, text, slug) in enumerate(found):
    if level not in levels:
      continue
    inside = index > parent and all(found[i][1] > top for i in range(parent + 1, index + 1))
    if level == top or (inside and level <= rest):
      item = f"**{text}**" if index == current else f"[{text}](#{slug})"
      lines.append(f"{'  ' * (level - top)}- {item}")
  return [SECTION_START, "<details name=\"toc\">", "<summary>Contents</summary>", "", *lines, "", "</details>", END]


def without_sections(lines: list[str]) -> list[str]:
  """Remove the boxes that --sections added, with the blank line before each.

  Args:
    lines: The file's lines.

  Returns:
    The lines without section boxes.

  Examples:
    >>> without_sections(["## A", "", SECTION_START, "x", END, "", "text"])
    ['## A', '', 'text']
  """
  out: list[str] = []
  index = 0
  while index < len(lines):
    if lines[index] == SECTION_START and END in lines[index:]:
      if out and not out[-1]:
        out.pop()
      index = lines.index(END, index) + 1
      continue
    out.append(lines[index])
    index += 1
  return out


def with_sections(lines: list[str], levels: range) -> list[str]:
  """Add a box under every heading at the given levels, except where a full list already is.

  Args:
    lines: The file's lines, without section boxes.
    levels: Heading levels that get a box, and that the boxes list.

  Returns:
    The lines with a box after each of those headings.

  Examples:
    >>> out = with_sections(["# T", "## A", "", "text", "## B", "", "text"], range(2, 4))
    >>> [line for line in out if line.startswith(("#", "- "))]
    ['# T', '## A', '- **A**', '- [B](#b)', '## B', '- [A](#a)', '- **B**']
  """
  found = headings(lines)
  full = {number for number, line in enumerate(lines) if START_RE.match(line.strip())}
  boxes = {}
  for index, (number, level, _, _) in enumerate(found):
    following = found[index + 1][0] if index + 1 < len(found) else len(lines)
    if level in levels and not any(number < start < following for start in full):
      boxes[number] = section_box(found, index, levels)
  out: list[str] = []
  for number, line in enumerate(lines):
    out.append(line)
    if number in boxes:
      out += ["", *boxes[number]]
  return out


def on_github() -> bool:
  """Tell whether this repo lives on GitHub.

  Returns:
    True in GitHub Actions, or when the origin remote points to github.com.
  """
  if os.environ.get("GITHUB_ACTIONS") == "true":
    return True
  remote = subprocess.run(["git", "remote", "get-url", "origin"], capture_output=True, text=True, check=False)  # noqa: S607  git from PATH, like pre-commit itself
  return "github.com" in remote.stdout


def main() -> int:
  """Run the script on the files given on the command line.

  Returns:
    0 when all is well, 1 with --check when a file would change.
  """
  parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
  parser.add_argument("files", nargs="*", type=Path)
  parser.add_argument("--check", action="store_true", help="change nothing, exit 1 if a file would change")
  parser.add_argument("--if-github", action="store_true", help="do nothing unless the repo is on GitHub")
  parser.add_argument("--restore", action="store_true", help="turn generated lists back into [TOC] or [[_TOC_]]")
  parser.add_argument("--details", action="store_true", help="put the list in a collapsible box")
  parser.add_argument("--sections", action="store_true", help="also put a small box under every heading")
  parser.add_argument("--min-level", type=int, default=2, help="highest heading level to list, default 2 (##)")
  parser.add_argument("--max-level", type=int, default=3, help="lowest heading level to list, default 3 (###)")
  args = parser.parse_args()
  if args.if_github and not on_github():
    return 0
  levels = range(args.min_level, args.max_level + 1)
  changed = []
  for path in args.files:
    old = path.read_text(encoding="utf-8")
    new = update(old, levels, restore=args.restore, details=args.details, sections=args.sections)
    if new != old:
      changed.append(path)
      if not args.check:
        path.write_text(new, encoding="utf-8")
  for path in changed:
    print(f"{'Would update' if args.check else 'Updated'} {path}")  # noqa: T201  command-line output
  return 1 if args.check and changed else 0


if __name__ == "__main__":
  sys.exit(main())
