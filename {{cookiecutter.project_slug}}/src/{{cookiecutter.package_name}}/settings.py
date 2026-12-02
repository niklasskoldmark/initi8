"""Settings and secrets for {{cookiecutter.project_slug}}, read from outside the project folder.

Each setting comes from the first place that has it:

1. Arguments to `Settings(...)`. Tests use this.
2. Environment variables, like `{{cookiecutter.package_name.upper()}}_API_TOKEN`. A password manager can set them when it starts the program:
   `op run` for 1Password, `bws run` for Bitwarden, `doppler run`, `infisical run` or `sops exec-env`.
3. `.env` in the project folder. Only names, URLs and paths. Never secrets: coding assistants can read the project folder.
4. One file per setting in `~/.config/{{cookiecutter.project_slug}}/secrets/`, named like its environment variable, like `{{cookiecutter.package_name.upper()}}_API_TOKEN`.
5. The system's keychain, through keyring: the macOS Keychain, Windows Credential Manager, or the Secret Service on Linux.
   Store a secret with: `uvx keyring set {{cookiecutter.project_slug}} api_token`.

Another password manager or secret store becomes a sixth place: a source class like `KeyringSource`, added in `settings_customise_sources`.
pydantic-settings has sources for AWS Secrets Manager, Azure Key Vault and Google Secret Manager.
"""

from pathlib import Path
from typing import Any

import keyring
from keyring.errors import KeyringError
from pydantic import SecretStr
from pydantic.fields import FieldInfo
from pydantic_settings import BaseSettings, PydanticBaseSettingsSource, SettingsConfigDict

SERVICE = "{{cookiecutter.project_slug}}"
CONFIG_DIR = Path.home() / ".config" / SERVICE
SECRETS_DIR = CONFIG_DIR / "secrets"


class KeyringSource(PydanticBaseSettingsSource):
  """Reads settings from the system's keychain, saved under the service name `SERVICE` and the field's name."""

  def get_field_value(self, field: FieldInfo, field_name: str) -> tuple[Any, str, bool]:  # noqa: ARG002  the signature pydantic-settings calls
    """Looks up one setting in the keychain.

    Args:
      field: The field's definition. Not needed here.
      field_name: The field's name, used as the keychain entry's user name.

    Returns:
      The value, or None if the keychain has none or can't be reached. Then the field's name, and False: the value is a plain string.
    """
    try:
      value = keyring.get_password(SERVICE, field_name)
    except KeyringError:
      value = None
    return value, field_name, False

  def __call__(self) -> dict[str, Any]:
    """Collects every setting the keychain has a value for.

    Returns:
      The settings found, by field name.
    """
    found = {}
    for field_name, field in self.settings_cls.model_fields.items():
      value, key, _is_complex = self.get_field_value(field, field_name)
      if value is not None:
        found[key] = value
    return found


class Settings(BaseSettings):
  """The project's settings. Replace the two examples with your own.

  Examples:
    >>> Settings(api_token="not-a-real-token").api_token.get_secret_value()
    'not-a-real-token'
    >>> Settings(api_token="not-a-real-token").api_token
    SecretStr('**********')
  """

  model_config = SettingsConfigDict(
    env_prefix="{{cookiecutter.package_name.upper()}}_",
    env_file=".env",
    secrets_dir=SECRETS_DIR if SECRETS_DIR.is_dir() else None,
    extra="ignore",
  )

  api_url: str = "https://api.example.invalid"
  api_token: SecretStr | None = None

  @classmethod
  def settings_customise_sources(
    cls,
    settings_cls: type[BaseSettings],
    init_settings: PydanticBaseSettingsSource,
    env_settings: PydanticBaseSettingsSource,
    dotenv_settings: PydanticBaseSettingsSource,
    file_secret_settings: PydanticBaseSettingsSource,
  ) -> tuple[PydanticBaseSettingsSource, ...]:
    """Sets the order of the places a setting comes from. The first one that has it wins.

    Args:
      settings_cls: The settings class.
      init_settings: Arguments to `Settings(...)`.
      env_settings: Environment variables.
      dotenv_settings: The `.env` file.
      file_secret_settings: The files in `SECRETS_DIR`.

    Returns:
      The sources, in order.
    """
    return (init_settings, env_settings, dotenv_settings, file_secret_settings, KeyringSource(settings_cls))
