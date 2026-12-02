"""Pre-generation hook: stops with a clear message before a bad answer becomes a broken project."""

import keyword
import re
import sys

PROJECT_SLUG = "{{ cookiecutter.project_slug }}"
PACKAGE_NAME = "{{ cookiecutter.package_name }}"
CLASS_NAME = "{{ cookiecutter.class_name }}"
PYTHON_REQUIRES = "{{ cookiecutter.python_requires }}"
PYTHON_NEWEST = "{{ cookiecutter._python_newest }}"

errors = []

# A normalized PyPI name: lowercase letters and digits, single hyphens, underscores or dots between them.
if not re.fullmatch(r"[a-z0-9]+([._-][a-z0-9]+)*", PROJECT_SLUG):
  errors.append(f"project_slug {PROJECT_SLUG!r}: use lowercase letters, digits and single hyphens, like my-package.")

# The import name must be a Python identifier, and lowercase by convention.
if not re.fullmatch(r"[a-z_][a-z0-9_]*", PACKAGE_NAME):
  errors.append(f"package_name {PACKAGE_NAME!r}: use lowercase letters, digits and underscores, like my_package.")

# A keyword can't be imported. A standard library name would be shadowed, or would shadow your package.
# test and tests clash with the tests/ folder when pytest imports the test files.
if keyword.iskeyword(PACKAGE_NAME) or PACKAGE_NAME in sys.stdlib_module_names or PACKAGE_NAME in {"test", "tests"}:
  errors.append(f"package_name {PACKAGE_NAME!r}: that name is taken by Python or by the tests folder. Pick another.")

# The main class in core.py. CapWords by convention, like MyPackage.
if not CLASS_NAME.isidentifier() or keyword.iskeyword(CLASS_NAME):
  errors.append(f"class_name {CLASS_NAME!r}: use letters and digits, like MyPackage.")

# CI and the classifiers are built from the oldest version, so it must have this simple form.
match = re.fullmatch(r">=3\.(\d+)", PYTHON_REQUIRES)
newest = int(PYTHON_NEWEST.split(".")[1])
if not match:
  errors.append(f"python_requires {PYTHON_REQUIRES!r}: use the form >=3.11.")
elif not 11 <= int(match.group(1)) <= newest:  # noqa: PLR2004  the oldest version the template supports
  errors.append(f"python_requires {PYTHON_REQUIRES!r}: pick a version from 3.11 to {PYTHON_NEWEST}.")

if errors:
  print("\n".join(["initi8 can't create the project:", *errors]), file=sys.stderr)  # noqa: T201  shown to the person running cookiecutter
  sys.exit(1)
