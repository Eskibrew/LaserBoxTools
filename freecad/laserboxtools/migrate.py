# SPDX-License-Identifier: LGPL-2.1-or-later
# SPDX-FileCopyrightText: 2026 EskiBrew
# SPDX-FileNotice: Part of the FreeCAD project.

################################################################################
#                                                                              #
#   FreeCAD is free software: you can redistribute it and/or modify            #
#   it under the terms of the GNU Lesser General Public License as             #
#   published by the Free Software Foundation, either version 2.1              #
#   of the License, or (at your option) any later version.                     #
#                                                                              #
#   FreeCAD is distributed in the hope that it will be useful,                 #
#   but WITHOUT ANY WARRANTY; without even the implied warranty                #
#   of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.                    #
#   See the GNU Lesser General Public License for more details.                #
#                                                                              #
#   You should have received a copy of the GNU Lesser General Public           #
#   License along with FreeCAD. If not, see https://www.gnu.org/licenses       #
#                                                                              #
################################################################################

import importlib.util
from pathlib import Path

_LEGACY = {
    "src.lasertabs": Path(__file__).resolve().parent / "legacy" / "lasertabs.py",
    "src.laserslots": Path(__file__).resolve().parent / "legacy" / "laserslots.py",
    "src.laserlivinghinge": Path(__file__).resolve().parent / "legacy" / "laserlivinghinge.py",
}

class LegacySrcFinder:
    def find_spec(self, fullname, path, target=None):
        if fullname == "src":
            return importlib.util.spec_from_loader(fullname, self, is_package=True)
        legacy_file = _LEGACY.get(fullname)
        if legacy_file is None:
            return None
        return importlib.util.spec_from_file_location(fullname, legacy_file)

    def create_module(self, spec):
        return None

    def exec_module(self, module):
        # Used only for the synthetic package "src".
        module.__path__ = []