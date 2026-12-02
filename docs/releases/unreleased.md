# Unreleased

## Import rules skip type-only imports

- import-linter no longer counts imports under `if TYPE_CHECKING:`. They never run, so they can't cause a circular import. Models that point at each other, like SQLModel tables with relationships, need them. See [Import rules](../../README.md#import-rules).

Existing projects: the update adds `exclude_type_checking_imports = true` to `[tool.importlinter]` in `pyproject.toml`. If you added that line yourself, at the same place, it merges without a conflict.
