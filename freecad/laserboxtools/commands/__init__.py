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
laserboxtools Command Module

Commands in FreeCAD are the primary way to expose functionality to the user through
toolbar buttons, menu items, or direct invocation via FreeCADGui.runCommand().

Each command is a Python class that must implement:
    - GetResources(): Returns a dict with 'Pixmap' (icon path), 'MenuText',
      'ToolTip', and optionally 'Accel' (keyboard shortcut). Use translate
      for translatable strings.
    - Activated(): Called when the command is triggered (button press or shortcut).
    - IsActive(): Returns True if the command is available, False to grey it out.

Commands are registered with FreeCADGui.addCommand(name, commandObject) where name
must be a unique string (typically 'WorkbenchName_CommandName'). Registration is
usually done in init_gui.py or the workbench's Initialize() method.

Commands only work in GUI mode and are typically defined per workbench. For scriptable
operations, consider providing a corresponding Python function alongside the command.

Notice:
    Adding commands with FreeCADGui.addCommand(...) does not create Menus or Toolbar actions automatically.
    Once the command is added, it can be used via FreeCADGui.runCommand().
    To create actual Gui menus/toolbars etc.. you need to implement a Workbench or a Workbench Manipulator or
    use direct Qt (PySide) api.

Good practices:
    - define each command in its own python module
    - Always add commands prefixed by Addon name or Addon name abbr
    - Only add commands when Gui is Up
    - Do not change command names as it will break macros referencing them
    - Export command classes here it to make it explicit public
"""

from .make_box_command import LBMakeBoxCommand as LBMakeBoxCommand
from .add_tabs_command import LBTabsCommand as LBTabsCommand
from .add_slots_command import LBSlotsCommand as LBSlotsCommand
from .living_hinge_command import LBLivingHingeCommand as LBLivingHingeCommand