"""{{cookiecutter.project_slug}} core."""

from __future__ import annotations

from typing import Any


class {{cookiecutter.project_slug}}:
  """{{cookiecutter.project_description}}.

  Args:
    **kwargs: Configuration options.
  """

  def __init__(self, **kwargs: Any) -> None:
    """Initialize {{cookiecutter.project_slug}}."""
    self._config = kwargs
