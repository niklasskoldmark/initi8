"""Does and checks the one-time setup steps in SETUP.md, and keeps an issue for each open step.

Usage: python3 .github/scripts/setup_checklist.py <command>
  apply   Does the steps gh can do, then ticks the boxes of the steps that are done.
  check   Only ticks the boxes of the steps that are done. Changes nothing on GitHub.
  issues  Opens an issue for each open step, and closes the issue of a ticked one. The Setup workflow runs this.

A step in SETUP.md is one line: - [ ] **Title** (setup:id): what it is and how to do it.
The steps gh can check or do are in CHECKS and ACTIONS, by id. The others are ticked by hand.
"""

from collections.abc import Callable
from dataclasses import dataclass
import json
from pathlib import Path
import re
import subprocess
import sys

SETUP = Path("SETUP.md")
# Steps GitHub only offers for free on public repos. On a private repo, they need a paid add-on.
PAID_ON_PRIVATE = {"push-protection", "codeql", "auto-merge"}
RULESETS = Path(".github/rulesets")
STEP = re.compile(r"^- \[(?P<done>[ x])\] \*\*(?P<title>.+?)\*\* \(setup:(?P<id>[\w-]+)\): (?P<text>.*)$", re.MULTILINE)
LABEL = "setup"

# Runs gh with the given arguments. Returns True if it worked, and what it printed.
Gh = Callable[[list[str]], tuple[bool, str]]


@dataclass
class Step:
  """One line in SETUP.md."""

  id: str
  title: str
  text: str
  done: bool


def steps(text: str) -> list[Step]:
  """Finds the steps in SETUP.md.

  Args:
    text: The file's text.

  Returns:
    The steps, in order.

  Examples:
    >>> steps("- [x] **Alerts** (setup:alerts): turn them on.")[0]
    Step(id='alerts', title='Alerts', text='turn them on.', done=True)
  """
  return [Step(match["id"], match["title"], match["text"], match["done"] == "x") for match in STEP.finditer(text)]


def tick(text: str, ids: set[str]) -> str:
  """Ticks the boxes of the given steps.

  Args:
    text: The file's text.
    ids: The steps that are done.

  Returns:
    The text with those boxes ticked. Other lines stay as they are.
  """

  def replace(match: re.Match[str]) -> str:
    line = match.group(0)
    return line.replace("- [ ]", "- [x]", 1) if match["id"] in ids else line

  return STEP.sub(replace, text)


def run_gh(arguments: list[str]) -> tuple[bool, str]:
  """Runs gh, the GitHub command line.

  Args:
    arguments: The arguments after gh.

  Returns:
    True if gh succeeded, and its output.
  """
  result = subprocess.run(["gh", *arguments], capture_output=True, text=True, check=False)  # noqa: S603, S607  gh from PATH, arguments from this script
  return result.returncode == 0, result.stdout


def enabled(gh: Gh, path: str) -> bool:
  """Reads an endpoint that answers with {"enabled": true or false}.

  Args:
    gh: Runs gh.
    path: The API path.

  Returns:
    True if it's enabled.
  """
  ok, output = gh(["api", path])
  return ok and json.loads(output or "{}").get("enabled") is True


def names(gh: Gh, kind: str) -> set[str]:
  """Lists the repo's variables or secrets.

  Args:
    gh: Runs gh.
    kind: variable or secret.

  Returns:
    Their names.
  """
  ok, output = gh([kind, "list", "--json", "name"])
  return {item["name"] for item in json.loads(output)} if ok and output else set()


def is_public(gh: Gh, repo: str) -> bool:
  """Says whether the repo is public.

  Args:
    gh: Runs gh.
    repo: owner/name.

  Returns:
    True for a public repo.
  """
  ok, output = gh(["api", f"repos/{repo}", "--jq", ".visibility"])
  return ok and output.strip() == "public"


def push_protection_status(gh: Gh, repo: str) -> str:
  """Reads whether secret scanning push protection is on.

  Args:
    gh: Runs gh.
    repo: owner/name.

  Returns:
    enabled, disabled, or nothing if GitHub doesn't say.
  """
  _ok, output = gh(["api", f"repos/{repo}", "--jq", ".security_and_analysis.secret_scanning_push_protection.status"])
  return output.strip()


def has_update_credentials(gh: Gh, _repo: str) -> bool:
  """Says whether the Template update workflow has a GitHub App or a token.

  Args:
    gh: Runs gh.
    _repo: Not needed: gh uses the repo of the current folder.

  Returns:
    True if the App's variable or the token's secret is there.
  """
  return "TEMPLATE_UPDATE_APP_CLIENT_ID" in names(gh, "variable") or "TEMPLATE_UPDATE_TOKEN" in names(gh, "secret")


def ruleset_name(path: Path) -> str:
  """Reads a ruleset's name from its file.

  Args:
    path: A JSON file in .github/rulesets.

  Returns:
    Its name.
  """
  return json.loads(path.read_text(encoding="utf-8"))["name"]


def missing_rulesets(gh: Gh, repo: str) -> list[Path]:
  """Finds the rulesets in .github/rulesets that GitHub doesn't have, by name.

  Args:
    gh: Runs gh.
    repo: owner/name.

  Returns:
    Their files. GitHub only needs a ruleset with the same name: its rules are yours to change there.
  """
  ok, output = gh(["api", f"repos/{repo}/rulesets", "--jq", ".[].name"])
  on_github = set(output.splitlines()) if ok else set()
  return [path for path in sorted(RULESETS.glob("*.json")) if ruleset_name(path) not in on_github]


def has_auto_merge(gh: Gh, repo: str) -> bool:
  """Says whether auto-merge is allowed, and every ruleset in .github/rulesets is on GitHub.

  Args:
    gh: Runs gh.
    repo: owner/name.

  Returns:
    True if both are there.
  """
  allowed = gh(["api", f"repos/{repo}", "--jq", ".allow_auto_merge"])[1].strip() == "true"
  return allowed and not missing_rulesets(gh, repo)


def enable_auto_merge(gh: Gh, repo: str) -> None:
  """Allows auto-merge, and creates the rulesets GitHub doesn't have yet.

  Args:
    gh: Runs gh.
    repo: owner/name.
  """
  gh(["api", "-X", "PATCH", f"repos/{repo}", "-F", "allow_auto_merge=true"])
  for path in missing_rulesets(gh, repo):
    gh(["api", "-X", "POST", f"repos/{repo}/rulesets", "--input", str(path)])


def enable_push_protection(gh: Gh, repo: str) -> None:
  """Turns on secret scanning, and its push protection.

  Args:
    gh: Runs gh.
    repo: owner/name.
  """
  scanning = "security_and_analysis[secret_scanning][status]=enabled"
  protection = "security_and_analysis[secret_scanning_push_protection][status]=enabled"
  gh(["api", "-X", "PATCH", f"repos/{repo}", "-f", scanning, "-f", protection])


def enable_pages(gh: Gh, repo: str) -> None:
  """Publishes the gh-pages branch with GitHub Pages, once the Docs workflow has made the branch.

  Args:
    gh: Runs gh.
    repo: owner/name.
  """
  branch_exists, _output = gh(["api", f"repos/{repo}/branches/gh-pages"])
  if branch_exists:
    gh(["api", "-X", "POST", f"repos/{repo}/pages", "-f", "source[branch]=gh-pages", "-f", "source[path]=/"])


def enable_vulnerability_reporting(gh: Gh, repo: str) -> None:
  """Turns on private vulnerability reporting. GitHub only offers it for public repos.

  Args:
    gh: Runs gh.
    repo: owner/name.
  """
  if is_public(gh, repo):
    gh(["api", "-X", "PUT", f"repos/{repo}/private-vulnerability-reporting"])


# How to tell whether a step is done, by id. Steps without a check are ticked by hand.
CHECKS: dict[str, Callable[[Gh, str], bool]] = {
  "dependabot-alerts": lambda gh, repo: gh(["api", f"repos/{repo}/vulnerability-alerts"])[0],
  "dependabot-security-updates": lambda gh, repo: enabled(gh, f"repos/{repo}/automated-security-fixes"),
  "vulnerability-reporting": lambda gh, repo: not is_public(gh, repo) or enabled(gh, f"repos/{repo}/private-vulnerability-reporting"),
  "push-protection": lambda gh, repo: push_protection_status(gh, repo) == "enabled",
  "template-updates": has_update_credentials,
  "auto-merge": has_auto_merge,
  "pages": lambda gh, repo: gh(["api", f"repos/{repo}/pages"])[0],
  "codeql": lambda gh, repo: gh(["api", f"repos/{repo}/code-scanning/default-setup", "--jq", ".state"])[1].strip() == "configured",
}

# How to do a step with gh, by id. A step may fail, for example on a plan without the feature. Then it stays open.
ACTIONS: dict[str, Callable[[Gh, str], object]] = {
  "dependabot-alerts": lambda gh, repo: gh(["api", "-X", "PUT", f"repos/{repo}/vulnerability-alerts"]),
  "dependabot-security-updates": lambda gh, repo: gh(["api", "-X", "PUT", f"repos/{repo}/automated-security-fixes"]),
  "vulnerability-reporting": enable_vulnerability_reporting,
  "push-protection": enable_push_protection,
  "auto-merge": enable_auto_merge,
  "pypi": lambda gh, repo: gh(["api", "-X", "PUT", f"repos/{repo}/environments/pypi"]),
  "pages": enable_pages,
  "codeql": lambda gh, repo: gh(["api", "-X", "PATCH", f"repos/{repo}/code-scanning/default-setup", "-f", "state=configured"]),
}


def check(gh: Gh, repo: str, todo: list[Step], *, apply: bool) -> tuple[set[str], list[str]]:
  """Finds the open steps that are done, after doing the ones gh can do if asked.

  Args:
    gh: Runs gh.
    repo: owner/name.
    todo: The steps in SETUP.md.
    apply: Do the steps gh can do first.

  Returns:
    The ids of the open steps that are done now, and a report line for each step.
  """
  done, report = set(), []
  for step in todo:
    if step.done:
      report.append(f"TRUE    {step.title}")
      continue
    if apply and step.id in ACTIONS:
      ACTIONS[step.id](gh, repo)
    if step.id not in CHECKS:
      report.append(f"MANUAL  {step.title}: tick it in SETUP.md when it's done")
    elif CHECKS[step.id](gh, repo):
      done.add(step.id)
      report.append(f"TRUE    {step.title}")
    elif step.id in PAID_ON_PRIVATE and not is_public(gh, repo):
      report.append(f"NOT AVAILABLE  {step.title}: paid on a private repo. Close its issue as not planned, unless you buy it")
    else:
      report.append(f"FALSE   {step.title}")
  return done, report


def sync_issues(gh: Gh, todo: list[Step]) -> list[str]:
  """Opens an issue for each open step that never had one, and closes the issue of each ticked step.

  An issue someone closed stays closed, so closing one as not planned skips its step.

  Args:
    gh: Runs gh.
    todo: The steps in SETUP.md.

  Returns:
    A report line for each issue opened or closed.
  """
  gh(["label", "create", LABEL, "--color", "0e8a16", "--description", "A one-time setup step from SETUP.md", "--force"])
  ok, output = gh(["issue", "list", "--label", LABEL, "--state", "all", "--limit", "500", "--json", "number,state,body"])
  issues = {}
  for issue in json.loads(output) if ok and output else []:
    marker = re.search(r"<!-- setup:([\w-]+) -->", issue["body"] or "")
    if marker:
      issues[marker.group(1)] = issue

  report = []
  for step in todo:
    issue = issues.get(step.id)
    if not step.done and issue is None:
      how = "Tick its box in `SETUP.md` when it's done, and this issue closes. Close it as not planned to skip it."
      body = f"{step.text}\n\n{how}\n\n<!-- setup:{step.id} -->"
      gh(["issue", "create", "--title", f"Setup: {step.title}", "--label", LABEL, "--body", body])
      report.append(f"Opened an issue: {step.title}")
    elif step.done and issue is not None and issue["state"] == "OPEN":
      gh(["issue", "close", str(issue["number"]), "--comment", "Done: ticked in SETUP.md."])
      report.append(f"Closed issue #{issue['number']}: {step.title}")
  return report


def main(arguments: list[str], gh: Gh = run_gh) -> int:
  """Runs one of the three commands.

  Args:
    arguments: The command line, without the script's name.
    gh: Runs gh.

  Returns:
    0 when it worked, 2 for a wrong command line.
  """
  if arguments not in (["apply"], ["check"], ["issues"]):
    print(__doc__)  # noqa: T201  command-line output
    return 2
  text = SETUP.read_text(encoding="utf-8")
  todo = steps(text)
  if arguments == ["issues"]:
    report = sync_issues(gh, todo)
  else:
    _ok, repo = gh(["repo", "view", "--json", "nameWithOwner", "--jq", ".nameWithOwner"])
    done, report = check(gh, repo.strip(), todo, apply=arguments == ["apply"])
    SETUP.write_text(tick(text, done), encoding="utf-8")
  print("\n".join(report) or "Nothing to do.")  # noqa: T201  command-line output
  return 0


if __name__ == "__main__":
  sys.exit(main(sys.argv[1:]))
