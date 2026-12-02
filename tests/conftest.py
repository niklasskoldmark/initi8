"""Shared fixtures: load markdown_toc.py as a module, and generate projects from the template."""

from collections.abc import Callable
import importlib.util
from pathlib import Path
from types import ModuleType

from cookiecutter.main import cookiecutter
import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="session")
def toc() -> ModuleType:
  """Load .github/scripts/markdown_toc.py. It's a script, not a package, so it can't be imported by name.

  Returns:
    The script as a module.
  """
  spec = importlib.util.spec_from_file_location("markdown_toc", ROOT / ".github" / "scripts" / "markdown_toc.py")
  assert spec
  assert spec.loader
  module = importlib.util.module_from_spec(spec)
  spec.loader.exec_module(module)
  return module


@pytest.fixture
def generate(tmp_path: Path) -> Callable[..., Path]:
  """Generate projects from the template, in a temporary folder.

  Returns:
    A function that takes answers as keyword arguments, and returns the new project's folder.
  """

  def run(**context: str) -> Path:
    return Path(cookiecutter(str(ROOT), no_input=True, extra_context=context, output_dir=str(tmp_path)))

  return run
