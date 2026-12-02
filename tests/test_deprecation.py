# This code is a Qiskit project.
#
# (C) Copyright IBM 2026.
#
# This code is licensed under the Apache License, Version 2.0. You may
# obtain a copy of this license in the LICENSE.txt file in the root directory
# of this source tree or at http://www.apache.org/licenses/LICENSE-2.0.
#
# Any modifications or derivative works of this code must retain this
# copyright notice, and modified files need to carry a notice indicating
# that they have been altered from the originals.

"""Tests for the deprecation warnings pointing users to ``qiskit_mitigation.slc``.

Each import runs in a fresh interpreter, because a module only warns the first time it is imported,
and with Python's default warning filters, so that the tests check what a user actually sees.
"""

from __future__ import annotations

import os
import subprocess
import sys

import pytest

PACKAGE_WARNING = "The qiskit-addon-slc package is deprecated"


def _stderr_of(statement: str, cwd) -> str:
    env = {key: value for key, value in os.environ.items() if key != "PYTHONWARNINGS"}
    result = subprocess.run(
        [sys.executable, "-c", statement],
        capture_output=True,
        text=True,
        check=True,
        cwd=cwd,
        env=env,
    )
    return result.stderr


@pytest.mark.parametrize(
    "statement, module",
    [
        ("from qiskit_addon_slc.bounds import compute_forward_bounds", "bounds"),
        ("from qiskit_addon_slc.bounds.forward import compute_forward_bounds", "bounds"),
        ("import qiskit_addon_slc.utils", "utils"),
        ("from qiskit_addon_slc.visualization import render_bounds", "visualization"),
        ("from qiskit_addon_slc import globals", "globals"),
    ],
)
def test_submodule_warns_with_new_location(statement, module, tmp_path):
    """Importing a public module shows the package warning and one naming its new location."""
    stderr = _stderr_of(statement, tmp_path)
    assert stderr.count("DeprecationWarning") == 2, stderr
    assert PACKAGE_WARNING in stderr
    assert f"`qiskit_addon_slc.{module}` import location is deprecated" in stderr
    assert f"`qiskit_mitigation.slc.{module}`" in stderr
    # The warnings are attributed to the importing code, not to this package.
    assert all(line.startswith("<string>:1:") for line in stderr.splitlines() if "Warning" in line)


def test_top_level_package_warns(tmp_path):
    """Importing the top-level package shows a single warning."""
    stderr = _stderr_of("import qiskit_addon_slc", tmp_path)
    assert stderr.count("DeprecationWarning") == 1, stderr
    assert PACKAGE_WARNING in stderr
    assert "`qiskit_mitigation.slc`" in stderr


def test_internal_import_of_globals_does_not_warn(tmp_path):
    """The bounds modules import ``globals`` themselves, which must not warn about ``globals``."""
    stderr = _stderr_of("import qiskit_addon_slc.bounds", tmp_path)
    assert "qiskit_addon_slc.globals" not in stderr
