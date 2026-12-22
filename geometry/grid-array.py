#name=geometry/grid-array
#help=grid array
# The point array has three points: the origin, the column step, and
# the row step. nx and ny are the number of columns and rows. The top
# cell stores a single array element, not twelve copies. A correct run
# has one cell-reference array that points at the leaf.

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
leaf = drawing.addCell().thisCell
leaf.cellName = "dot"
leaf.addBox(0, 0, 100, 80, 1)

drawing.newCell()
top = drawing.currentCell
top.cellName = "grid"

grid = pointArray()
grid.attach(0, 0)
grid.attach(300, 0)
grid.attach(0, 200)
top.addCellrefArray(leaf, grid, 4, 3)

array = top.firstElement.thisElement
if array is None or not array.isCellrefArray():
    fail("array")
if array.depend().cellName != "dot":
    fail("leaf")
top.selectAll()
if top.countSelectCellrefarray() != 1:
    fail("count")
print("ok: grid-array")
