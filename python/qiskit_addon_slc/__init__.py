# This code is a Qiskit project.
#
# (C) Copyright IBM 2025.
#
# This code is licensed under the Apache License, Version 2.0. You may
# obtain a copy of this license in the LICENSE.txt file in the root directory
# of this source tree or at http://www.apache.org/licenses/LICENSE-2.0.
#
# Any modifications or derivative works of this code must retain this
# copyright notice, and modified files need to carry a notice indicating
# that they have been altered from the originals.

# Warning: this module is not documented and it does not have an RST file.
# If we ever publicly expose interfaces users can import from this module,
# we should set up its RST file.

"""Shaded lightcones."""

from warnings import warn

# `stacklevel=2` attributes the warning to the code importing this package (the import machinery's
# own frames are skipped), so Python's default filters show it to users. With `stacklevel=1`, it
# would be attributed to this module and hidden by the default `DeprecationWarning` filter.
warn(
    "The qiskit-addon-slc package is deprecated and will not receive further updates. Its "
    "functionality has moved to the `qiskit_mitigation.slc` module of the qiskit-mitigation "
    "package. Users are encouraged to migrate to the new package and import locations.",
    category=DeprecationWarning,
    stacklevel=2,
)
