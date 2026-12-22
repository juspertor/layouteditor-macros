#name=geometry/arc
#help=arc
# addPolygonArc builds a polygon, not a circle element. The angles are
# in degrees. 0 to 180 is the upper half of a ring from radius 300 to
# radius 800. A correct run is one polygon that reaches x = 800.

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
cell.cellName = "arc"
cell.addPolygonArc(point(0, 0), 300, 800, 0, 180, 1)

cell.selectAll()
if cell.countSelectPolygon() != 1:
    fail("polygon")
if cell.countSelectCircles() != 0:
    fail("circle")
if cell.maximum().x() < 790 or cell.maximum().x() > 800:
    fail("extent " + str(cell.maximum().x()))
print("ok: arc")
