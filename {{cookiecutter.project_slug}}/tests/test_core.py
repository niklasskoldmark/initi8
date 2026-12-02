"""Tests for {{cookiecutter.project_slug}}.core."""

from {{cookiecutter.project_slug}} import {{cookiecutter.class_name}}


def test_create():
  instance = {{cookiecutter.class_name}}(option=1)
  assert instance._config == {"option": 1}
