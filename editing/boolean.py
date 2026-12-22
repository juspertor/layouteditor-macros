#name=editing/boolean
#help=boolean
# The two source rectangles overlap in a 500 by 500 square. addA and
# addB load those rectangles without using the selection. The result
# of each operation is written on the active layer. A correct run has
# intersection area 250000, difference area 750000, and union area
# 1750000.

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


opened = window()
drawing = opened.drawing
drawing.newCell()
cell = drawing.currentCell
cell.cellName = "boolean"

a = rect()
a.set(0, 0, 1000, 1000)
b = rect()
b.set(500, 500, 1500, 1500)
cell.addBox(a, 1)
cell.addBox(b, 2)


def combine(layer, operation):
    opened.booleanTool.clear()
    opened.booleanTool.addA(a)
    opened.booleanTool.addB(b)
    drawing.activeLayer = layer
    operation()


combine(3, opened.booleanTool.aMultiB)
combine(4, opened.booleanTool.aMinusB)
combine(5, opened.booleanTool.aPlusB)

intersection = cell.areaLayer(3)
difference = cell.areaLayer(4)
union = cell.areaLayer(5)
if abs(intersection - 250000) > 1:
    fail("intersection " + str(intersection))
if abs(difference - 750000) > 1:
    fail("difference " + str(difference))
if abs(union - 1750000) > 1:
    fail("union " + str(union))
print("ok: boolean")
