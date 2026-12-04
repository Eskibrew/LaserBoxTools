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
GUI entry point for the addon.

This file is imported by FreeCAD after __init__.py when the GUI is available.
It runs only in GUI mode and is the place for GUI-related initialization:
registering workbenches, toolbars, menus, and loading icons/translations.

FreeCAD loading sequence:
    1. freecad.<module_name>.__init__.py (headless, always runs)
    2. freecad.<module_name>.init_gui.py (GUI only, runs when GUI is available)

Keep this file fast - it runs on every FreeCAD GUI startup.
"""

from .resources import Resources
from .commands import LBMakeBoxCommand, LBTabsCommand, LBSlotsCommand, LBLivingHingeCommand
from .laser_box_tools_workbench import LaserBoxToolsWorkbench

# Install icons (optional)
Resources.gui_register_icons()

# Install translations (if any)
Resources.gui_register_translations()

# Install commands
LBMakeBoxCommand.Install()
LBTabsCommand.Install()
LBSlotsCommand.Install()
LBLivingHingeCommand.Install()

# Install workbench
LaserBoxToolsWorkbench.Install()

