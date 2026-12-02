# private

Your own space in the project. Everything here except this file stays out of git.

Use it for:

- One-off scripts to explore the code or an API
- Notes, links to AI sessions, debugging logs
- Test data you can't commit

Organize it with as many subfolders as you like. git ignores them all.

## One-off scripts

`uv sync` installs the project into `.venv` in editable mode.
So a script anywhere in this folder can import the package directly, with no path tricks:

```python
from {{cookiecutter.package_name}} import {{cookiecutter.class_name}}

print({{cookiecutter.class_name}}(option=1))
```

Run it with `uv run python private/try_this.py`.
In VS Code, open the file and use Run Python File. VS Code uses `.venv` from `.vscode/settings.json`.

ruff, ty, pytest and cSpell skip this folder, so rough code is fine here.

## Output files

VS Code's Run Python File starts the script in the script's own folder.
That's `python.terminal.executeInFileDir` in `.vscode/settings.json`.
So `open("output.txt", "w")` writes next to the script, not in the project root.

`uv run` in the terminal starts in the folder you are in.
To always write next to the script, build the path from the script's location:

```python
from pathlib import Path

HERE = Path(__file__).parent
(HERE / "output.txt").write_text("result")
```

## Keep in mind

- This folder only exists on your machine. It isn't backed up with the repo, and a fresh clone only has this README.
- Put a conclusion that matters to others in the repo: a commit message, the main README or a `docs/decisions/` note.
- Secrets belong in `.env` or a password manager. This folder isn't encrypted.
