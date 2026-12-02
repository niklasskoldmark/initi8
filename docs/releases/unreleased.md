# Unreleased

## Turning on an option

- `scripts/template-update.sh --enable <option>` turns on a template option in an existing project, as a pull request of its own. It stays on the project's current release, so the pull request holds only that option. Like `use_settings` or `use_devcontainer`. See [Turning on an option](../../README.md#turning-on-an-option).
- `--continue` works for both kinds of branch, `template-update` and `enable-<option>`, with a commit message to match.

## Template blocks

- A file can now be the project's own and still have parts the template keeps current. `AGENTS.md` marks each template section with `<!-- initi8:begin name -->` and `<!-- initi8:end name -->`. After an update, `.github/scripts/template_blocks.py` replaces only the text inside the blocks, in files on the skip list. See [Template blocks](../../README.md#template-blocks).
- Text outside the blocks never changes. A new block is added after the one before it. A block the template dropped is kept and reported. `<!-- initi8:own name -->` keeps a block as your own.
- New projects skip `AGENTS.md` and `ARCHITECTURE.md` on updates too, besides `README.md` and `CHANGELOG.md`.
- `scripts/template-update.sh` and the weekly Template update workflow both run the block sync.

Existing projects: the update changes `scripts/template-update.sh`, `scripts/README.md`, `CONTRIBUTING.md` and the Template update workflow, and adds the markers to `AGENTS.md`. After that update, add `"AGENTS.md"` and `"ARCHITECTURE.md"` to `"skip"` in `.cruft.json`.
