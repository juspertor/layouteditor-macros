#name=editing/group-flatten
#help=group flatten
# group moves the selected shapes into the other cell. It does not
# insert a reference, so the script adds one at the origin. flatSelect
# replaces that selected reference with the shapes. A correct run has
# the two boxes back in the top cell.

import sys
import LayoutScript
from LayoutScript import *


def window():
    opened = project.currentLayout()
    if opened is None:
        opened = project.newLayout()
    return opened


def fail(message):
    print("FAIL: " + message)
    sys.exit(1)


drawing = window().drawing
drawing.newCell()
top = drawing.currentCell
top.cellName = "group-flatten"
top.addBox(0, 0, 100, 100, 1)
top.addBox(300, 0, 100, 100, 1)

grouped = drawing.addCell().thisCell
grouped.cellName = "grouped"
top.selectAll()
top.group(grouped)

top.selectAll()
if top.countSelectBox() != 0:
    fail("top still has boxes")
grouped.selectAll()
if grouped.countSelectBox() != 2:
    fail("grouped")
grouped.deselectAll()

top.addCellref(grouped, point(0, 0))
top.selectAll()
top.flatSelect()
top.selectAll()
if top.countSelectBox() != 2 or top.countSelectCellref() != 0:
    fail("flat")
print("ok: group-flatten")
