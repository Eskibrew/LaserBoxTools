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

"""
Entry point for the addon (headless mode).

This file is loaded once during FreeCAD initialization if the addon is not disabled.
It runs in headless mode, so no Gui imports or calls are allowed here.

FreeCAD discovers addons using the native namespace package structure:
    freecad/<module_name>/

The parent `freecad/` package uses native namespace packaging (no __init__.py),
allowing multiple addons to coexist under the same freecad namespace.

Loading sequence:
    1. FreeCAD imports freecad.<module_name> (this file) during startup
    2. If FreeCAD is running with GUI, it later imports init_gui.py in the same package
    3. GUI-related code (workbenches, toolbars, etc.) belongs in init_gui.py

Keep this file fast - it runs on every FreeCAD startup.
"""

# Old files store proxies as src.lasertabs.*. During document restore FreeCAD
# allows that import only if the module is already loaded, or if its file path
# matches an entry in FreeCAD.__ModDirs__.
# Importing LegacySrcFinder here marks the module as loaded by the addon before any document opens.

import sys
from freecad.laserboxtools.migrate import LegacySrcFinder

if not any(isinstance(finder, LegacySrcFinder) for finder in sys.meta_path):
    sys.meta_path.append(LegacySrcFinder())
