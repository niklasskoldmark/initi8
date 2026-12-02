"""Creates the GitHub App for template updates from a manifest, or connects the one you made before to this repo.

Usage: python3 .github/scripts/github_app.py [--name NAME] [--org ORGANIZATION] [--new]

The first time, it opens GitHub's page for a new App, with the name and permissions filled in. You click Create.
GitHub then sends a code to a small web server this script runs on your computer, at 127.0.0.1.
The script swaps the code for the App's client ID and private key, with gh.
It keeps them in ~/.config/initi8/github-app/, readable only by you, so your next project can use the same App.

Every time, it stores the client ID as the variable TEMPLATE_UPDATE_APP_CLIENT_ID in this repo,
and the key as the secret TEMPLATE_UPDATE_APP_KEY. Then it opens the page where you install the App on this repo.
The key is never printed.
"""

import argparse
from collections.abc import Callable
import html
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import secrets
import subprocess
import sys
from urllib.parse import parse_qs, urlparse
import webbrowser

FOLDER = Path.home() / ".config" / "initi8" / "github-app"
# What the Template update workflow needs: push the branch, change workflow files, open the pull request, close its issue.
PERMISSIONS = {"contents": "write", "pull_requests": "write", "workflows": "write", "issues": "write"}

# Runs gh with the given arguments, and what to send to its input. Returns True if it worked, and what it printed.
Gh = Callable[[list[str], str | None], tuple[bool, str]]


def run_gh(arguments: list[str], given: str | None = None) -> tuple[bool, str]:
  """Runs gh, the GitHub command line.

  Args:
    arguments: The arguments after gh.
    given: Text to send to gh's input, like a secret. Never on the command line, where other programs could see it.

  Returns:
    True if gh succeeded, and its output.
  """
  result = subprocess.run(["gh", *arguments], input=given, capture_output=True, text=True, check=False)  # noqa: S603, S607  gh from PATH, arguments from this script
  return result.returncode == 0, result.stdout


def manifest(name: str, repo: str, redirect_url: str) -> dict:
  """Describes the App for GitHub's manifest flow.

  Args:
    name: The App's name. You can still change it on GitHub's page.
    repo: owner/name of this repo, as the App's homepage.
    redirect_url: Where GitHub sends the code, on this computer.

  Returns:
    The manifest.

  Examples:
    >>> manifest("me-updates", "me/tool", "http://127.0.0.1:1/done")["default_permissions"]["workflows"]
    'write'
  """
  return {
    "name": name,
    "url": f"https://github.com/{repo}",
    "hook_attributes": {"url": f"https://github.com/{repo}", "active": False},
    "redirect_url": redirect_url,
    "public": False,
    "default_permissions": PERMISSIONS,
    "default_events": [],
  }


def form_page(action: str, described: dict) -> str:
  """A page that sends the manifest to GitHub as soon as it opens.

  Args:
    action: GitHub's address for a new App, with the state in it.
    described: The manifest.

  Returns:
    The page's HTML.
  """
  value = html.escape(json.dumps(described))
  return (
    "<!doctype html><title>Create the GitHub App</title>"
    f'<form id="form" method="post" action="{html.escape(action)}"><input type="hidden" name="manifest" value="{value}">'
    "<p>Opening GitHub... <button>Continue</button></p></form>"
    '<script>document.getElementById("form").submit()</script>'
  )


def wait_for_code(repo: str, name: str, organization: str | None, open_page: Callable[[str], object] = webbrowser.open) -> str:
  """Runs the manifest flow in the browser, and waits for GitHub's code.

  Args:
    repo: owner/name of this repo.
    name: The App's name.
    organization: Create the App for this organization instead of your account.
    open_page: Opens a page in the browser.

  Returns:
    The code to swap for the App's details.
  """
  state = secrets.token_urlsafe(16)
  received: dict[str, str] = {}
  port: list[int] = []

  class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
      """Serves the form, and takes the code when GitHub sends the browser back."""
      address = urlparse(self.path)
      query = parse_qs(address.query)
      if address.path == "/done" and query.get("state") == [state] and "code" in query:
        received["code"] = query["code"][0]
        page = "<p>The App is created. You can close this tab, and go back to the terminal.</p>"
      elif address.path == "/":
        owner = f"organizations/{organization}/" if organization else ""
        action = f"https://github.com/{owner}settings/apps/new?state={state}"
        page = form_page(action, manifest(name, repo, f"http://127.0.0.1:{port[0]}/done"))
      elif address.path == "/done":
        # Not the state this script sent. Someone else's request, so it's refused, and the wait goes on.
        self.send_error(400, "Unknown state")
        return
      else:
        self.send_error(404)
        return
      self.send_response(200)
      self.send_header("Content-Type", "text/html; charset=utf-8")
      self.end_headers()
      self.wfile.write(page.encode())

    def log_message(self, format: str, *args: object) -> None:  # noqa: A002  the name BaseHTTPRequestHandler uses
      """Keeps the terminal quiet."""

  with HTTPServer(("127.0.0.1", 0), Handler) as server:
    port.append(server.server_port)
    url = f"http://127.0.0.1:{port[0]}/"
    print(f"Opening {url} in your browser. If it doesn't open, open it yourself.")  # noqa: T201  command-line output
    open_page(url)
    server.timeout = 3600
    while "code" not in received:
      server.handle_request()
  return received["code"]


def save(app: dict, folder: Path | None = None) -> None:
  """Keeps the App's details, and its key readable only by you.

  Args:
    app: What GitHub returned for the new App.
    folder: Where to keep them. Default: FOLDER.
  """
  folder = folder or FOLDER
  folder.mkdir(parents=True, exist_ok=True)
  folder.chmod(0o700)
  key = folder / f"{app['slug']}.pem"
  key.touch(mode=0o600)
  key.write_text(app["pem"], encoding="utf-8")
  details = {"slug": app["slug"], "client_id": app["client_id"], "id": app["id"], "key": str(key)}
  (folder / "app.json").write_text(json.dumps(details, indent=2) + "\n", encoding="utf-8")


def load(folder: Path | None = None) -> dict | None:
  """Reads the App made before.

  Args:
    folder: Where its details are kept. Default: FOLDER.

  Returns:
    The App's details, or None if there's none.
  """
  details = (folder or FOLDER) / "app.json"
  return json.loads(details.read_text(encoding="utf-8")) if details.is_file() else None


def connect(gh: Gh, app: dict) -> bool:
  """Stores the App's client ID and key in this repo, for the Template update workflow.

  Args:
    gh: Runs gh.
    app: The App's details, from load().

  Returns:
    True if both were stored.
  """
  variable, _output = gh(["variable", "set", "TEMPLATE_UPDATE_APP_CLIENT_ID", "--body", app["client_id"]], None)
  key = Path(app["key"]).read_text(encoding="utf-8")
  secret, _output = gh(["secret", "set", "TEMPLATE_UPDATE_APP_KEY"], key)
  return variable and secret


def main(arguments: list[str], gh: Gh = run_gh) -> int:
  """Creates or reuses the App, stores it in this repo, and opens the page to install it.

  Args:
    arguments: The command line, without the script's name.
    gh: Runs gh.

  Returns:
    0 when it worked, 1 when it didn't.
  """
  parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
  parser.add_argument("--name", help="the App's name. Default: <owner>-template-updates")
  parser.add_argument("--org", help="create the App for this organization, instead of your account")
  parser.add_argument("--new", action="store_true", help="create a new App, even if you made one before")
  options = parser.parse_args(arguments)

  _ok, repo = gh(["repo", "view", "--json", "nameWithOwner", "--jq", ".nameWithOwner"], None)
  repo = repo.strip()
  app = None if options.new else load()
  if app is None:
    name = options.name or f"{repo.split('/')[0]}-template-updates"
    code = wait_for_code(repo, name, options.org)
    ok, output = gh(["api", "-X", "POST", f"app-manifests/{code}/conversions"], None)
    if not ok:
      print("GitHub didn't return the App. Start again within an hour of creating it, or delete it on GitHub and start over.")  # noqa: T201  command-line output
      return 1
    save(json.loads(output))
    app = load()
  if app is None or not connect(gh, app):
    print("Couldn't store the variable or the secret in this repo. Check that gh is logged in, with access to it.")  # noqa: T201  command-line output
    return 1
  install = f"https://github.com/apps/{app['slug']}/installations/new"
  print(f"Stored the App {app['slug']} in {repo}. Now install it on this repo: {install}")  # noqa: T201  command-line output
  webbrowser.open(install)
  return 0


if __name__ == "__main__":
  sys.exit(main(sys.argv[1:]))
