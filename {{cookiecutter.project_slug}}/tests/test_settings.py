from typing import Never

import keyring
from keyring.errors import NoKeyringError
import pytest

from {{cookiecutter.package_name}} import settings
from {{cookiecutter.package_name}}.settings import Settings

TOKEN_VARIABLE = "{{cookiecutter.package_name.upper()}}_API_TOKEN"


# The token's value. Fails the test if there is no token.
def token(found):
  assert found.api_token is not None
  return found.api_token.get_secret_value()


@pytest.fixture(autouse=True)
def isolated(monkeypatch, tmp_path):
  """No real environment, .env, secret files or keychain in these tests."""
  monkeypatch.delenv(TOKEN_VARIABLE, raising=False)
  monkeypatch.chdir(tmp_path)
  monkeypatch.setattr(keyring, "get_password", lambda _service, _name: None)
  monkeypatch.setitem(Settings.model_config, "secrets_dir", None)


def test_defaults_without_any_source():
  assert Settings().api_token is None
  assert Settings().api_url == "https://api.example.invalid"


def test_reads_the_environment(monkeypatch):
  monkeypatch.setenv(TOKEN_VARIABLE, "from-the-environment")
  assert token(Settings()) == "from-the-environment"


def test_reads_the_keychain_under_the_project_name(monkeypatch):
  stored = {(settings.SERVICE, "api_token"): "from-the-keychain"}
  monkeypatch.setattr(keyring, "get_password", lambda service, name: stored.get((service, name)))
  assert token(Settings()) == "from-the-keychain"


def test_environment_wins_over_the_keychain(monkeypatch):
  monkeypatch.setattr(keyring, "get_password", lambda _service, _name: "from-the-keychain")
  monkeypatch.setenv(TOKEN_VARIABLE, "from-the-environment")
  assert token(Settings()) == "from-the-environment"


def test_reads_a_secret_file(tmp_path):
  (tmp_path / TOKEN_VARIABLE).write_text("from-a-file", encoding="utf-8")
  assert token(Settings(_secrets_dir=tmp_path)) == "from-a-file"


def test_works_without_a_keychain(monkeypatch):
  def no_keychain(_service, _name) -> Never:
    raise NoKeyringError

  monkeypatch.setattr(keyring, "get_password", no_keychain)
  assert Settings().api_token is None


def test_never_shows_a_secret_in_its_text():
  assert "not-a-real-token" not in repr(Settings(api_token="not-a-real-token"))
