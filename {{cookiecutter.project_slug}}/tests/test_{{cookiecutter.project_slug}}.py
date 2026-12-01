"""Tests for {{cookiecutter.project_slug}}."""

import {{cookiecutter.project_slug}}
from {{cookiecutter.project_slug}} import {{cookiecutter.class_name}}


def test_version():
  assert {{cookiecutter.project_slug}}.__version__ == "{{cookiecutter.initial_version}}"


def test_create():
  instance = {{cookiecutter.class_name}}(option=1)
  assert instance._config == {"option": 1}
