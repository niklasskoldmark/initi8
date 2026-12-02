"""Updates the parts of a file that the initi8 template owns, and leaves the rest alone.

A file the project skips on template updates, like AGENTS.md, can still hold blocks that the template keeps current:

    <!-- initi8:begin working-style -->
    ...the template's text...
    <!-- initi8:end working-style -->

This script renders the template at a release with the project's answers from .cruft.json.
Then, for each file on the skip list, it replaces the text inside each block with the template's.

- Text outside the blocks is never changed.
- A block that is new in the template is added after the block before it, or at the end.
- A block the template no longer has is kept, and reported.
- To keep a block as your own, replace its two markers with one line: <!-- initi8:own working-style -->.

Usage: uv run python .github/scripts/template_blocks.py [--checkout <release>]
"""

import argparse
import json
from pathlib import Path
import re
import sys
import tempfile

BLOCK = re.compile(r"<!-- initi8:begin (?P<name>[\w-]+) -->\n(?P<body>.*?)<!-- initi8:end (?P=name) -->\n?", re.DOTALL)
OWN = re.compile(r"<!-- initi8:own (?P<name>[\w-]+) -->")


def blocks(text: str) -> dict[str, re.Match[str]]:
  r"""Finds the template's blocks in a text.

  Args:
    text: The file's text.

  Returns:
    Each block's match, by name, in the order they appear.

  Examples:
    >>> list(blocks("a\n<!-- initi8:begin x -->\nb\n<!-- initi8:end x -->\n"))
    ['x']
  """
  return {match["name"]: match for match in BLOCK.finditer(text)}


def sync(project: str, template: str) -> tuple[str, list[str], list[str]]:
  """Brings the template's blocks into the project's text.

  Args:
    project: The project's version of the file.
    template: The template's version of the file, rendered with the project's answers.

  Returns:
    The new text, the names of the blocks it added, and the names of blocks the template no longer has.
  """
  ours = blocks(project)
  theirs = blocks(template)
  owned = {match["name"] for match in OWN.finditer(project)}

  # Replace from the end, so the positions of earlier blocks stay valid.
  text = project
  for name in reversed(list(ours)):
    if name in theirs:
      match = ours[name]
      text = text[: match.start("body")] + theirs[name]["body"] + text[match.end("body") :]

  added = []
  names = list(theirs)
  for position, name in enumerate(names):
    if name in ours or name in owned:
      continue
    current = blocks(text)
    earlier = [previous for previous in names[:position] if previous in current]
    block = theirs[name].group(0)
    if earlier:
      end = current[earlier[-1]].end()
      text = text[:end] + "\n" + block + text[end:]
    else:
      text = text.rstrip("\n") + "\n\n" + block
    added.append(name)

  removed = [name for name in ours if name not in theirs]
  return text, added, removed


def render(cruft: dict, checkout: str, folder: Path) -> Path:
  """Renders the template at a release, with the project's answers.

  Args:
    cruft: The contents of .cruft.json.
    checkout: The release or commit to render.
    folder: An empty folder to render into.

  Returns:
    The rendered project's folder.
  """
  from cookiecutter import main as cookiecutter_main  # noqa: PLC0415  only needed here, and cruft brings it in

  answers = {key: value for key, value in cruft["context"]["cookiecutter"].items() if not key.startswith("_")}
  template, output = cruft["template"], str(folder)
  rendered = cookiecutter_main.cookiecutter(template, checkout=checkout, no_input=True, extra_context=answers, output_dir=output)
  return Path(rendered)


def main() -> int:
  """Syncs the blocks in every skipped file that has them.

  Returns:
    0 when done.
  """
  parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
  parser.add_argument("--checkout", help="the template release to take the blocks from. Default: the one in .cruft.json")
  arguments = parser.parse_args()

  cruft = json.loads(Path(".cruft.json").read_text(encoding="utf-8"))
  checkout = arguments.checkout or cruft.get("checkout") or cruft["commit"]
  messages = []
  with tempfile.TemporaryDirectory() as folder:
    rendered = render(cruft, checkout, Path(folder))
    for name in cruft.get("skip", []):
      project_file, template_file = Path(name), rendered / name
      if not (project_file.is_file() and template_file.is_file()):
        continue
      before = project_file.read_text(encoding="utf-8")
      after, added, removed = sync(before, template_file.read_text(encoding="utf-8"))
      if after != before:
        project_file.write_text(after, encoding="utf-8")
        messages.append(f"{name}: updated the template's blocks")
      messages += [f"{name}: added the new block {block}" for block in added]
      messages += [f"{name}: the template no longer has the block {block}. It's kept. Remove it if you don't need it." for block in removed]
  if messages:
    print("\n".join(messages))  # noqa: T201  command-line output
  return 0


if __name__ == "__main__":
  sys.exit(main())
