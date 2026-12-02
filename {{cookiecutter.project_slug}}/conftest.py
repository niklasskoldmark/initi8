"""Pytest setup for the tests and the doctests."""

import os

# --doctest-modules imports every module under testpaths.
# tests/integration calls real services. It only runs when RUN_INTEGRATION_TESTS is set.
# To skip doctests for a module whose optional dependency is missing, add its path here.
collect_ignore = [] if os.environ.get("RUN_INTEGRATION_TESTS") else ["tests/integration"]
