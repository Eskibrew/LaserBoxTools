# SPDX-License-Identifier: LGPL-2.1-or-later
# SPDX-FileCopyrightText: 2022 EskiBrew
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
see: https://wiki.freecad.org/Scripted_objects
"""

from __future__ import annotations
from ..resources import Resources

import FreeCADGui as Gui


class MakeBoxViewProvider:
    """
    ViewProvider with custom Icon.
    """

    def __init__(self, obj: Gui.ViewProviderDocumentObject) -> None:
        obj.Proxy = self

    def getIcon(self) -> str:
        return Resources.icon("box.svg")
