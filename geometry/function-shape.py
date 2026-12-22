#name=geometry/function-shape
#help=function shape
# The vertices come from a formula. x runs from -100 to 100. Integer
# division makes y exact: at x = 100, y is 1000. addPolygon closes the
# outline. A correct run is one polygon from y = 0 to y = 1000.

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
cell = drawing.currentCell
cell.cellName = "function-shape"

pts = pointArray()
for x in range(-100, 101, 20):
    y = x * x // 10
    pts.attach(x, y)
cell.addPolygon(pts, 1)

cell.selectAll()
if cell.countSelectPolygon() != 1:
    fail("polygon")
if cell.minimum().y() != 0 or cell.maximum().y() != 1000:
    fail("y")
if cell.minimum().x() != -100 or cell.maximum().x() != 100:
    fail("x")
print("ok: function-shape")
