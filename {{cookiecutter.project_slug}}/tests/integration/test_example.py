"""Integration tests against real services.

Plain pytest skips this folder. The Integration workflow runs it with RUN_INTEGRATION_TESTS=1.
Run it locally with: RUN_INTEGRATION_TESTS=1 uv run pytest tests/integration --no-cov
Replace this example with real tests. Read credentials from environment variables, never from files in git.
"""

import os

import pytest

TOKEN = os.environ.get("EXAMPLE_API_TOKEN")


@pytest.mark.skipif(not TOKEN, reason="EXAMPLE_API_TOKEN is not set")
def test_example_service():
  assert TOKEN
