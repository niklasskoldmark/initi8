"""Pytest setup for the tests and the doctests."""

# --doctest-modules imports every module under testpaths.
# tests/integration is for scripts that call real services, so pytest leaves it alone.
# To skip doctests for a module whose optional dependency is missing, add its path here.
collect_ignore = ["tests/integration"]
