"""Release notes for initi8, kept in docs/releases/ so they travel with the repo.

docs/releases/unreleased.md collects the notes for the next release.
At a release, bump-my-version calls `prepare`, which renames it to v<version>.md and starts a new one.
`readme` keeps the What's new block in README.md in step with the newest files.
`notes` writes the body of the GitHub Release for a tag: the file's text, then git-cliff's list of commits.
"""

import argparse
import datetime as dt
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent.parent
RELEASES = ROOT / "docs" / "releases"
UNRELEASED = RELEASES / "unreleased.md"
README = ROOT / "README.md"
REPO_URL = "https://github.com/niklasskoldmark/initi8"
PLACEHOLDER = "Nothing yet. Add a line for each change that matters to a project, and what to do about it."
START = "<!-- releases start: generated from docs/releases/. Edit those files, not this block. -->"
END = "<!-- releases end -->"
TOC_BOX = re.compile(r"<!-- TOC section: generated.*?<!-- TOC end -->\n\n?", re.DOTALL)
SHOWN = 3
FILE_LINK = "](../../README.md#"
LOCAL_LINK = re.compile(r"\]\((?!https?://|\.\./|#|mailto:)")


def version_key(path: Path) -> tuple[int, ...]:
  """Sort key for a release file name like v0.21.0.md.

  Args:
    path: The release file.

  Returns:
    The version numbers, so v0.10.0 sorts after v0.9.0.

  Examples:
    >>> version_key(Path("v0.10.0.md")) > version_key(Path("v0.9.0.md"))
    True
  """
  return tuple(int(part) for part in path.stem.lstrip("v").split("."))


def releases() -> list[Path]:
  """List the release files, newest first.

  Returns:
    The v*.md files in docs/releases/.
  """
  return sorted(RELEASES.glob("v*.md"), key=version_key, reverse=True)


def body(text: str) -> str:
  r"""Drop the title line of a release file.

  Args:
    text: The file's content.

  Returns:
    Everything after the first line, without leading blank lines.

  Examples:
    >>> body("# v1.0.0 — 2026-12-02\n\n- A change\n")
    '- A change\n'
  """
  return text.split("\n", 1)[1].lstrip("\n") if "\n" in text else ""


def unreleased_body() -> str:
  """Read the notes for the next release.

  Returns:
    Its text without the title, or an empty string when there is nothing yet.
  """
  text = body(UNRELEASED.read_text(encoding="utf-8")).strip() if UNRELEASED.exists() else ""
  return "" if text in {"", PLACEHOLDER} else text + "\n"


def for_readme(text: str) -> str:
  r"""Fit a release file into README.md's What's new section.

  Args:
    text: A release file's content.

  Returns:
    The text two heading levels down, with links into the README made local.

  Examples:
    >>> for_readme("# v1.0.0\n\n## Topic\n\nSee [X](../../README.md#x) and [Y](before.md).\n")
    '### v1.0.0\n\n#### Topic\n\nSee [X](#x) and [Y](docs/releases/before.md).\n'
  """
  text = re.sub(r"^(#+) ", lambda match: "#" * (len(match.group(1)) + 2) + " ", text, flags=re.MULTILINE)
  text = LOCAL_LINK.sub("](docs/releases/", text)
  return text.replace(FILE_LINK, "](#").replace("](../../", "](")


def readme_block() -> str:
  """Build the What's new block: the notes so far, then the newest releases.

  Returns:
    The lines between the start and end comments.
  """
  parts = []
  if notes := unreleased_body():
    parts.append(for_readme("# Unreleased\n\n" + notes))
  parts += [for_readme(path.read_text(encoding="utf-8")) for path in releases()[:SHOWN]]
  return "\n".join(part.rstrip("\n") + "\n" for part in parts)


def update_readme(text: str) -> str:
  """Replace the What's new block in README.md.

  The table of contents boxes under its headings are left out of the comparison.
  So the block only changes when a release file did, and markdown_toc.py can add its boxes back.

  Args:
    text: README.md's content.

  Returns:
    The new content. The same as the input when the block is up to date.
  """
  start = text.index(START) + len(START) + 1
  end = text.index(END)
  new = readme_block() + "\n"
  if TOC_BOX.sub("", text[start:end]) == new:
    return text
  return text[:start] + new + text[end:]


def check() -> None:
  """Stop a release that has no notes, before anything is changed.

  bump-my-version runs this first, as a setup hook. So a refused release leaves no files to restore.

  Raises:
    SystemExit: When there are no notes for the release yet.
  """
  if not unreleased_body():
    msg = f"Write the release notes in {UNRELEASED.relative_to(ROOT)} first. A release without them tells a project nothing."
    raise SystemExit(msg)


def prepare(version: str, date: str) -> None:
  """Turn unreleased.md into the file for this release, and start a new one.

  Args:
    version: The new version, like 0.22.0.
    date: The release date, like 2026-12-02.
  """
  check()
  notes = unreleased_body()
  (RELEASES / f"v{version}.md").write_text(f"# v{version} — {date}\n\n{notes}", encoding="utf-8")
  UNRELEASED.write_text(f"# Unreleased\n\n{PLACEHOLDER}\n", encoding="utf-8")
  README.write_text(update_readme(README.read_text(encoding="utf-8")), encoding="utf-8")


def run(*command: str, check: bool = True) -> str:
  """Run git or git-cliff in the repo.

  Args:
    *command: The program and its arguments. Only fixed programs and a tag name, never shell text.
    check: Raise when the command fails.

  Returns:
    What the command printed.
  """
  return subprocess.run(command, capture_output=True, text=True, check=check, cwd=ROOT).stdout  # noqa: S603  programs from PATH: git, and git-cliff from the dev tools


def commits(tag: str) -> str:
  """List the commits in a release with git-cliff, as Markdown sections.

  Args:
    tag: The release tag, like v0.22.0.

  Returns:
    git-cliff's sections for the commits since the tag before it.
  """
  start = run("git", "describe", "--tags", "--abbrev=0", f"{tag}^", check=False).strip()
  if not start:
    start = run("git", "rev-list", "--max-parents=0", tag).split()[0]
  output = run("git-cliff", "--strip", "header", f"{start}..{tag}")
  lines = [line for line in output.splitlines() if not line.startswith("## [")]
  return "\n".join(lines).strip() + "\n"


def notes(tag: str) -> str:
  """Write the body of the GitHub Release for a tag.

  Args:
    tag: The release tag, like v0.22.0.

  Returns:
    The release file's text, then the list of commits.
  """
  path = RELEASES / f"{tag}.md"
  text = body(path.read_text(encoding="utf-8")) if path.exists() else ""
  # Other release files: on main, since older tags don't have docs/releases/. The README: as it was at this tag.
  text = LOCAL_LINK.sub(f"]({REPO_URL}/blob/main/docs/releases/", text)
  text = text.replace(FILE_LINK, f"]({REPO_URL}/blob/{tag}/README.md#").replace("](../../", f"]({REPO_URL}/blob/{tag}/")
  text = re.sub(r"^## ", "### ", text, flags=re.MULTILINE)
  changes = re.sub(r"^### ", "#### ", commits(tag), flags=re.MULTILINE)
  return f"{text}\n## Every change\n\n{changes}"


def main() -> int:
  """Run one of the commands: check, prepare, readme or notes.

  Returns:
    0 when all is well, 1 with readme --check when README.md is out of date.
  """
  parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
  commands = parser.add_subparsers(dest="command", required=True)
  prepare_parser = commands.add_parser("prepare", help="rename unreleased.md for a release")
  prepare_parser.add_argument("version")
  prepare_parser.add_argument("--date", default=dt.datetime.now(tz=dt.UTC).date().isoformat())
  readme_parser = commands.add_parser("readme", help="update the What's new block in README.md")
  readme_parser.add_argument("--check", action="store_true", help="change nothing, exit 1 if README.md would change")
  commands.add_parser("check", help="fail if there are no notes for the next release")
  notes_parser = commands.add_parser("notes", help="print the GitHub Release body for a tag")
  notes_parser.add_argument("tag")
  args = parser.parse_args()
  if args.command == "check":
    check()
  elif args.command == "prepare":
    prepare(args.version, args.date)
  elif args.command == "notes":
    sys.stdout.write(notes(args.tag))
  else:
    old = README.read_text(encoding="utf-8")
    new = update_readme(old)
    if new != old:
      if args.check:
        print("Would update README.md")  # noqa: T201  command-line output
        return 1
      README.write_text(new, encoding="utf-8")
      print("Updated README.md")  # noqa: T201
  return 0


if __name__ == "__main__":
  sys.exit(main())
