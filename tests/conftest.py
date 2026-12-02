"""Shared fixtures: load markdown_toc.py as a module, and generate projects from the template."""

from collections.abc import Callable
import importlib.util
from pathlib import Path
import shutil
import subprocess
from types import ModuleType

from cookiecutter.main import cookiecutter
import pytest

ROOT = Path(__file__).resolve().parent.parent


def load(path: str, name: str) -> ModuleType:
  """Load a script as a module. Scripts aren't in a package, so they can't be imported by name.

  Args:
    path: The script's path, from the repo's root.
    name: The name to give the module.

  Returns:
    The script as a module.
  """
  spec = importlib.util.spec_from_file_location(name, ROOT / path)
  assert spec
  assert spec.loader
  module = importlib.util.module_from_spec(spec)
  spec.loader.exec_module(module)
  return module


@pytest.fixture(scope="session")
def toc() -> ModuleType:
  """Load .github/scripts/markdown_toc.py.

  Returns:
    The script as a module.
  """
  return load(".github/scripts/markdown_toc.py", "markdown_toc")


@pytest.fixture(scope="session")
def release_notes() -> ModuleType:
  """Load .github/scripts/release_notes.py.

  Returns:
    The script as a module.
  """
  return load(".github/scripts/release_notes.py", "release_notes")


@pytest.fixture(scope="session")
def template(tmp_path_factory: pytest.TempPathFactory) -> Path:
  """Copy the files git tracks to a clean folder, and use that as the template.

  cookiecutter copies everything in the template folder, tracked or not.
  A leftover __pycache__, .ruff_cache or .DS_Store in a local clone would otherwise end up in the test projects.

  Returns:
    The clean copy of the repo.
  """
  tracked = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout.decode().split("\0")  # noqa: S607  git from PATH
  clean = tmp_path_factory.mktemp("initi8")
  for name in filter(None, tracked):
    if (ROOT / name).is_file():
      (clean / name).parent.mkdir(parents=True, exist_ok=True)
      shutil.copy2(ROOT / name, clean / name)
  return clean


@pytest.fixture
def generate(tmp_path: Path, template: Path) -> Callable[..., Path]:
  """Generate projects from the template, in a temporary folder.

  Returns:
    A function that takes answers as keyword arguments, and returns the new project's folder.
  """

  def run(**context: str) -> Path:
    # default_config: ignore ~/.cookiecutterrc, so personal defaults don't change what the tests see.
    return Path(cookiecutter(str(template), no_input=True, extra_context=context, output_dir=str(tmp_path), default_config=True))

  return run
