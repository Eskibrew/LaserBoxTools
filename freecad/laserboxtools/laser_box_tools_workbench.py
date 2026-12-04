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

"""Laser Box Tools FreeCAD Workbench."""

import FreeCAD as App
import FreeCADGui as Gui

translate = App.Qt.translate

from .resources import Resources
from .commands import LBMakeBoxCommand
from .commands import LBTabsCommand
from .commands import LBSlotsCommand
from .commands import LBLivingHingeCommand

class LaserBoxToolsWorkbench(Gui.Workbench):

    MenuText: str = translate(
            "Laser Box Tools",
            "Laser Box Tools",
        )

    ToolTip: str = translate(
            "Laser Box Tools",
            "Tools for making laser cut boxes",
        )

    Icon: str = Resources.icon("LBLogo-wb.svg")


    def Initialize(self) -> None:
        # This runs when the Workbench is first set up
        # App.Console.PrintMessage("Laser Box Tools Workbench initialized\n")
        # Adding menus and toolbars when the Workbench is active
        commands = [LBMakeBoxCommand.Name, LBTabsCommand.Name, LBSlotsCommand.Name, LBLivingHingeCommand.Name]
        self.appendToolbar("Laser Box Tools", commands)
        self.appendMenu("Laser Box Tools", commands)

    def Activated(self) -> None:
        # This runs each time you switch to the Workbench
        # App.Console.PrintMessage("Laser Box Tools Workbench activated\n")
        pass

    def Deactivated(self) -> None:
        # This runs each time you switch to a different Workbench
        # App.Console.PrintMessage("Laser Box Tools Workbench deactivated\n")
        pass

    def ContextMenu(self, recipient: str) -> None:
        # This runs when you right-click in the 3D view while the workbench is active
        # App.Console.PrintMessage("Laser Box Tools Workbench context menu\n")
        # Adding context menus when the Workbench is active
        self.appendContextMenu("", [LBMakeBoxCommand.Name, LBTabsCommand.Name, LBSlotsCommand.Name, LBLivingHingeCommand.Name])

    @classmethod
    def Install(cls) -> None:
        Gui.addWorkbench(cls)
