"""Copies the files listed in .github/sync-files.toml from other repos into this one.

Usage: python3 .github/scripts/sync_files.py
The File sync workflow runs it every week, and opens a pull request when a copy changed.
It reads through gh, so GH_TOKEN decides which repos it can see. Private ones need the GitHub App installed on them.

Each [[file]] entry in the list:
  repo  owner/name of the repo to copy from
  path  a file or a folder in that repo. A folder is copied with everything in it
  to    where it goes in this repo. Default: the same path
  ref   a branch, tag or commit. Default: the repo's default branch

It only adds and changes files. A file removed from a source folder stays here until you delete it.
"""

from collections.abc import Callable
from dataclasses import dataclass
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tomllib
from urllib.parse import quote

LIST = Path(".github/sync-files.toml")

# Runs gh with the given arguments. Returns True if it worked, and what it printed, as bytes.
Gh = Callable[[list[str]], tuple[bool, bytes]]


@dataclass
class Entry:
  """One [[file]] entry in the list."""

  repo: str
  path: str
  to: str
  ref: str = ""


def entries(text: str) -> list[Entry]:
  r"""Reads the entries from the list.

  Args:
    text: The TOML file's text.

  Returns:
    One Entry per [[file]], with to filled in.

  Raises:
    ValueError: An entry has no repo or path, or a target outside the project.

  >>> entries('[[file]]\nrepo = "me/data"\npath = "a.json"')
  [Entry(repo='me/data', path='a.json', to='a.json', ref='')]
  """
  result = []
  for item in tomllib.loads(text).get("file", []):
    if not item.get("repo") or not item.get("path"):
      message = f"Each [[file]] needs repo and path: {item}"
      raise ValueError(message)
    path = item["path"].strip("/")
    entry = Entry(item["repo"], path, item.get("to", path).rstrip("/"), item.get("ref", ""))
    check_target(entry.to)
    result.append(entry)
  return result


def check_target(to: str) -> None:
  """Stops a target that would write outside the project, or into .git.

  Args:
    to: The target path, relative to the project.

  Raises:
    ValueError: The target is absolute, goes up with .., or is inside .git.
  """
  parts = PurePosixPath(to).parts
  if not to or PurePosixPath(to).is_absolute() or ".." in parts or parts[0] == ".git":
    message = f"A target must be a path inside the project, not {to!r}"
    raise ValueError(message)


def run_gh(arguments: list[str]) -> tuple[bool, bytes]:
  """Runs gh, the GitHub command line.

  Args:
    arguments: The arguments after gh.

  Returns:
    True if gh succeeded, and its output.
  """
  result = subprocess.run(["gh", *arguments], capture_output=True, check=False)  # noqa: S603, S607  gh from PATH, arguments from this script
  return result.returncode == 0, result.stdout


def contents_path(repo: str, path: str, ref: str) -> str:
  """Builds the API path for a file or folder in a repo.

  Args:
    repo: owner/name.
    path: The path in the repo.
    ref: A branch, tag or commit, or empty for the default branch.

  Returns:
    The path for gh api.

  >>> contents_path("me/data", "tests/a b.json", "v1")
  'repos/me/data/contents/tests/a%20b.json?ref=v1'
  """
  url = f"repos/{repo}/contents/{quote(path)}"
  return f"{url}?ref={quote(ref)}" if ref else url


def fetch(gh: Gh, entry: Entry) -> dict[str, bytes]:
  """Downloads a file, or every file in a folder.

  Args:
    gh: Runs gh.
    entry: What to download.

  Returns:
    The content of each file, by its target path in this repo.

  Raises:
    RuntimeError: gh couldn't read it. The repo or path is wrong, or the token can't see the repo.
  """
  ok, output = gh(["api", contents_path(entry.repo, entry.path, entry.ref)])
  if not ok:
    message = f"Can't read {entry.path} in {entry.repo}. Check the path, and that the token or App can see the repo."
    raise RuntimeError(message)
  listing = json.loads(output)
  if isinstance(listing, dict):
    # One file. The raw content, since the JSON only has it for files up to 1 MB.
    ok, content = gh(["api", "-H", "Accept: application/vnd.github.raw", contents_path(entry.repo, entry.path, entry.ref)])
    if not ok:
      message = f"Can't download {entry.path} from {entry.repo}"
      raise RuntimeError(message)
    return {entry.to: content}
  files = {}
  for item in listing:
    if item["type"] not in ("file", "dir"):
      continue
    name = item["path"].removeprefix(entry.path).strip("/")
    inner = Entry(entry.repo, item["path"], f"{entry.to}/{name}", entry.ref)
    files.update(fetch(gh, inner))
  return files


def sync(gh: Gh, todo: list[Entry], root: Path) -> list[str]:
  """Writes the files that differ from their source.

  Args:
    gh: Runs gh.
    todo: The entries from the list.
    root: The project folder.

  Returns:
    The target paths that were added or changed.
  """
  changed = []
  for entry in todo:
    for to, content in fetch(gh, entry).items():
      target = root / to
      if target.is_file() and target.read_bytes() == content:
        continue
      target.parent.mkdir(parents=True, exist_ok=True)
      target.write_bytes(content)
      changed.append(to)
  return changed


def main(gh: Gh = run_gh) -> int:
  """Syncs the files in the list.

  Args:
    gh: Runs gh.

  Returns:
    0 when it worked, 1 when an entry is wrong or can't be read.
  """
  try:
    changed = sync(gh, entries(LIST.read_text(encoding="utf-8")) if LIST.is_file() else [], Path())
  except (ValueError, RuntimeError) as error:
    print(error, file=sys.stderr)  # noqa: T201  command-line output
    return 1
  print("\n".join(f"Changed: {path}" for path in changed) or "Every copy is up to date.")  # noqa: T201  command-line output
  return 0


if __name__ == "__main__":
  sys.exit(main())
