#name=learning/03-functions
#help=03 functions
# Learning Python for LayoutScript: functions.
#
# def names a function. A parameter with a default may be omitted at the
# call. Python does not pick one of several functions by argument type
# the way a C++ macro does; a default argument covers that case here.
# A correct run leaves two 200 by 200 boxes and a right edge at x = 1000.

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


def place(target, x, y, layer=1):
    return target.addBox(x, y, 200, 200, layer)


drawing = window().drawing
drawing.newCell()
cell = drawing.currentCell
cell.cellName = "functions"

place(cell, 0, 0)
place(cell, 800, 0, 2)

cell.selectAll()
if cell.countSelectBox() != 2:
    fail("count")
if cell.minimum().x() != 0 or cell.maximum().x() != 1000:
    fail("extent")
print("ok: 03-functions")
