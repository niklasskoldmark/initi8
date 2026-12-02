"""Tests for {{cookiecutter.package_name}}.core."""

from {{cookiecutter.package_name}} import {{cookiecutter.class_name}}


def test_create():
  instance = {{cookiecutter.class_name}}(option=1)
  assert instance._config == {"option": 1}
